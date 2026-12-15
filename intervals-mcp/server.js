import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { readFileSync } from "fs";
import { fileURLToPath } from "url";
import { dirname, join } from "path";

// Load .env manually (no dotenv ESM issues).
// Optional: in Claude Code Web / CI kommen die Keys als Umgebungsvariablen –
// dort gibt es keine .env, und bereits gesetzte Variablen werden nicht überschrieben.
const __dirname = dirname(fileURLToPath(import.meta.url));
const envPath = join(__dirname, ".env");
try {
  const envContent = readFileSync(envPath, "utf8");
  for (const line of envContent.split("\n")) {
    const [key, val] = line.split("=");
    if (key && val && !process.env[key.trim()]) process.env[key.trim()] = val.trim();
  }
} catch {
  // keine .env – Umgebungsvariablen müssen gesetzt sein
}
if (!process.env.INTERVALS_API_KEY || !process.env.INTERVALS_ATHLETE_ID) {
  console.error("intervals-mcp: INTERVALS_API_KEY / INTERVALS_ATHLETE_ID fehlen (.env oder Umgebungsvariablen)");
}

const API_KEY = process.env.INTERVALS_API_KEY;
const ATHLETE_ID = process.env.INTERVALS_ATHLETE_ID;
const BASE_URL = `https://intervals.icu/api/v1/athlete/${ATHLETE_ID}`;
const AUTH = "Basic " + Buffer.from(`API_KEY:${API_KEY}`).toString("base64");

// COROS-Uhrdaten (data/coros_wellness.json, tägliche Claude-Routine) über die Wellness legen –
// gleiche Logik wie apply_coros() in generate.py: HRV, Ruhepuls, echte Schlafzeit, Schritte von
// COROS; Gefühl, Gewicht, CTL/ATL bleiben intervals.icu. Fehlt ein COROS-Wert, gilt icu.
function applyCoros(wellness) {
  let days = {};
  try {
    days = JSON.parse(readFileSync(join(__dirname, "..", "data", "coros_wellness.json"), "utf8")).days ?? {};
  } catch {
    return wellness;
  }
  for (const w of wellness) {
    const day = days[(w.id ?? "").slice(0, 10)];
    if (!day) continue;
    if (day.asleep_min) w.sleepSecs = day.asleep_min * 60;
    if (day.hrv) w.hrv = day.hrv;
    if (day.rhr) w.restingHR = day.rhr;
    if (day.steps) w.steps = Math.max(day.steps, w.steps ?? 0);
  }
  return wellness;
}

async function apiFetch(path, options = {}) {
  const url = `${BASE_URL}${path}`;
  const res = await fetch(url, {
    ...options,
    headers: {
      Authorization: AUTH,
      "Content-Type": "application/json",
      ...(options.headers || {}),
    },
  });
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`intervals.icu API error ${res.status}: ${text}`);
  }
  return res.json();
}

function today() {
  return new Date().toISOString().split("T")[0];
}

function daysAgo(n) {
  const d = new Date();
  d.setDate(d.getDate() - n);
  return d.toISOString().split("T")[0];
}

// Intervalle einer Aktivität (/activity/{id}/intervals) kompakt aufbereiten.
// Quelle sind die Workout-Schritte (MyWhoosh/Tacx) bzw. Stefans Lap-Taste (COROS).
function formatIntervals(type, data) {
  const isRun = type === "Run";
  const mmss = s => `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, "0")}`;
  return (data.icu_intervals ?? []).map((i, idx) => {
    const t = i.moving_time ?? i.elapsed_time ?? 0;
    const row = {
      nr: idx + 1,
      typ: i.type,
      label: i.label ?? null,
      dauer: mmss(t),
      dauer_s: t,
      distanz_m: i.distance != null ? Math.round(i.distance) : null,
      hf: i.average_heartrate != null ? Math.round(i.average_heartrate) : null,
      hf_max: i.max_heartrate ?? null,
      // Laufkadenz liefert intervals.icu in Doppelschritten/min -> x2 (wie get_recent_activities)
      kadenz: i.average_cadence != null
        ? Math.round(isRun ? i.average_cadence * 2 : i.average_cadence)
        : null,
    };
    if (isRun) {
      row.pace_min_km = i.distance && t ? mmss(t / (i.distance / 1000)) : null;
    } else {
      row.watt = i.average_watts != null ? Math.round(i.average_watts) : null;
      row.np = i.weighted_average_watts != null ? Math.round(i.weighted_average_watts) : null;
    }
    return row;
  });
}
// ── Ende formatIntervals

// ────────────────────────────────────────────────────────────
// MCP Server setup
// ────────────────────────────────────────────────────────────

const server = new McpServer({
  name: "intervals-icu",
  version: "1.0.0",
});

// ── Tool 1: Aktuelle Fitness (CTL/ATL/TSB + HRV) ────────────
server.tool(
  "get_current_fitness",
  "Aktuelle Fitness-Metriken: CTL, ATL, TSB (Form), HRV, Ruhepuls, Schlaf, Körpergewicht. Liefert die letzten 7 Tage.",
  {},
  async () => {
    const oldest = daysAgo(7);
    const newest = today();
    const data = applyCoros(await apiFetch(
      `/wellness?oldest=${oldest}&newest=${newest}`
    ));
    if (!data.length) return { content: [{ type: "text", text: "Keine Wellness-Daten gefunden." }] };

    const latest = data[data.length - 1];
    const tsb = latest.ctl && latest.atl ? (latest.ctl - latest.atl).toFixed(1) : "n/a";

    // Gewicht: Stefan traegt es unregelmaessig ein -> letzten Wert im 7-Tage-
    // Fenster suchen, sonst 120 Tage zurueckschauen. Zusaetzlich der Schnitt der
    // letzten bis zu 7 Messungen, damit Tagesschwankungen nicht durchschlagen.
    const weightWindow = await apiFetch(`/wellness?oldest=${daysAgo(120)}&newest=${newest}`);
    const weightRows   = weightWindow.filter(d => d.weight);
    const cutoff30     = daysAgo(30);
    const recent30     = weightRows.filter(d => d.id >= cutoff30).map(d => d.weight);
    // Schnitt nur ueber die letzten 30 Tage – aeltere Messungen wuerden einen
    // Gewichtssprung verwaessern. Ohne Messung in 30 Tagen: nur letzter Einzelwert.
    const weightAvg = recent30.length
      ? (recent30.reduce((a, b) => a + b, 0) / recent30.length).toFixed(1)
      : null;
    const weightLatest = weightRows.length ? weightRows[weightRows.length - 1] : null;

    const summary = {
      datum: latest.id,
      CTL: latest.ctl?.toFixed(1) ?? "n/a",
      ATL: latest.atl?.toFixed(1) ?? "n/a",
      TSB: tsb,
      HRV: latest.hrv ?? "n/a",
      Ruhepuls: latest.restingHR ?? "n/a",
      Schlaf_h: latest.sleepSecs ? (latest.sleepSecs / 3600).toFixed(1) : "n/a",
      Gewicht_kg: weightLatest ? weightLatest.weight : "n/a",
      Gewicht_datum: weightLatest ? weightLatest.id : null,
      Gewicht_schnitt_30d_kg: weightAvg,
      Gewicht_messungen_30d: recent30.length,
      Verlauf_7Tage: data.map(d => ({
        datum: d.id,
        ctl: d.ctl?.toFixed(1),
        atl: d.atl?.toFixed(1),
        tsb: d.ctl && d.atl ? (d.ctl - d.atl).toFixed(1) : null,
        hrv: d.hrv,
        schlaf_h: d.sleepSecs ? (d.sleepSecs / 3600).toFixed(1) : null,
        gewicht: d.weight ?? null,
      }))
    };

    return {
      content: [{ type: "text", text: JSON.stringify(summary, null, 2) }],
    };
  }
);

// ── Tool 2: Aktivitäten ──────────────────────────────────────
server.tool(
  "get_recent_activities",
  "Letzte Aktivitäten (Rad + Lauf) mit TSS, Watt, HF, Dauer, Distanz, IF, Kadenz (Lauf in spm, Rad in rpm) und Lauf-Pace. Für Wochen-Retro und Checks.",
  {
    days: z.number().optional().describe("Wie viele Tage zurückschauen (default: 14)"),
  },
  async ({ days = 14 }) => {
    const oldest = daysAgo(days);
    const newest = today();
    const data = await apiFetch(
      `/activities?oldest=${oldest}&newest=${newest}`
    );

    if (!data.length) return { content: [{ type: "text", text: "Keine Aktivitäten gefunden." }] };

    const activities = data.map(a => ({
      datum: a.start_date_local?.split("T")[0],
      typ: a.type,
      name: a.name,
      dauer_min: a.moving_time ? Math.round(a.moving_time / 60) : null,
      distanz_km: a.distance ? (a.distance / 1000).toFixed(1) : null,
      tss: a.icu_training_load,
      avg_watt: a.icu_weighted_avg_watts,
      avg_hf: a.average_heartrate,
      max_hf: a.max_heartrate,
      ctl_danach: a.icu_ctl?.toFixed(1),
      atl_danach: a.icu_atl?.toFixed(1),
      rpe: a.icu_rpe ?? null,
      intensity_if: a.icu_intensity != null ? +(a.icu_intensity / 100).toFixed(2) : null,
      // intervals.icu liefert Laufkadenz in Doppelschritten/min (77 = 154 spm) -> x2
      kadenz: a.average_cadence != null
        ? Math.round(a.type === "Run" ? a.average_cadence * 2 : a.average_cadence)
        : null,
      pace_min_km: a.type === "Run" && a.distance && a.moving_time
        ? (() => { const s = Math.round(a.moving_time / (a.distance / 1000)); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`; })()
        : null,
    }));

    return {
      content: [{ type: "text", text: JSON.stringify(activities, null, 2) }],
    };
  }
);

// ── Tool 2b: Intervalle abgeschlossener Aktivitäten ─────────
server.tool(
  "get_activity_intervals",
  "Intervalle/Runden abgeschlossener Aktivitäten eines Tages (Rad + Lauf, auch MyWhoosh ohne Uhr): je Intervall Dauer, Distanz, Watt/NP bzw. Pace, HF Ø/max, Kadenz (Lauf spm, Rad rpm). Für den Intervall-Check in Retro und Rückmeldungen.",
  {
    datum: z.string().describe("Datum YYYY-MM-DD"),
    typ: z.string().optional().describe("Nur diesen Aktivitätstyp, z.B. Run, VirtualRide, Ride"),
  },
  async ({ datum, typ }) => {
    const acts = (await apiFetch(`/activities?oldest=${datum}&newest=${datum}`))
      .filter(a => !typ || a.type === typ);
    if (!acts.length) return { content: [{ type: "text", text: `Keine Aktivität am ${datum}.` }] };

    const API_ROOT = BASE_URL.replace(/\/athlete\/.*$/, "");
    const result = [];
    for (const a of acts) {
      const res = await fetch(`${API_ROOT}/activity/${a.id}/intervals`, { headers: { Authorization: AUTH } });
      if (!res.ok) throw new Error(`intervals.icu API error ${res.status}: ${await res.text()}`);
      result.push({
        id: a.id,
        name: a.name,
        typ: a.type,
        quelle: a.device_name ?? a.source ?? null,
        intervalle: formatIntervals(a.type, await res.json()),
      });
    }
    return { content: [{ type: "text", text: JSON.stringify(result, null, 2) }] };
  }
);

// ── Tool 3: Geplante Events lesen ───────────────────────────
server.tool(
  "get_planned_events",
  "Geplante Trainingseinheiten für eine Woche aus dem intervals.icu Kalender.",
  {
    oldest: z.string().describe("Startdatum YYYY-MM-DD"),
    newest: z.string().describe("Enddatum YYYY-MM-DD"),
  },
  async ({ oldest, newest }) => {
    const data = await apiFetch(`/events?oldest=${oldest}&newest=${newest}`);
    return {
      content: [{ type: "text", text: JSON.stringify(data, null, 2) }],
    };
  }
);

// ── Hilfsfunktion: Freitext gegen den Struktur-Parser absichern ──
// intervals.icu liest in der Description JEDE Zeile, die mit "- " beginnt,
// als Workout-Schritt und jede "N×"/"Nx"-Zeile als Wiederholungsblock.
// Prosa-Aufzählungen landen dadurch als Geister-Schritte im workout_doc
// (aus "- 8× 400m ..." wurde ein 8×-Block über 24000s).
// Deshalb: führende Bindestriche in Prosa durch "·" ersetzen.
function sanitizeProse(text) {
  return text
    .split("\n")
    .map(line => line.replace(/^(\s*)[-*]\s+/, "$1\u00b7 "))
    .join("\n");
}

// ── Hilfsfunktion: .zwo XML generieren ──────────────────────
function buildZwo(name, description, steps) {
  const xmlSteps = steps.map(s => {
    const p = (v) => (v / 100).toFixed(3);
    if (s.warmup) {
      return `    <Warmup Duration="${s.duration_secs}" PowerLow="${p(s.power_pct_low ?? 40)}" PowerHigh="${p(s.power_pct_high ?? s.power_pct ?? 55)}"/>`;
    } else if (s.cooldown) {
      // ZWO/intervals.icu: PowerLow = Startwert, PowerHigh = Endwert (auch beim Cooldown) → absteigend high → low
      const cdStart = s.power_pct_high ?? s.power_pct_start ?? s.power_pct ?? 55;
      const cdEnd = s.power_pct_low ?? s.power_pct_end ?? s.power_pct ?? 40;
      return `    <Cooldown Duration="${s.duration_secs}" PowerLow="${p(cdStart)}" PowerHigh="${p(cdEnd)}"/>`;
    } else if (s.reps) {
      return `    <IntervalsT Repeat="${s.reps}" OnDuration="${s.steps[0].duration_secs}" OffDuration="${s.steps[1]?.duration_secs ?? 60}" OnPower="${p(s.steps[0].power_pct ?? 100)}" OffPower="${p(s.steps[1]?.power_pct ?? 50)}"/>`;
    } else {
      return `    <SteadyState Duration="${s.duration_secs}" Power="${p(s.power_pct ?? 55)}"/>`;
    }
  }).join("\n");

  return `<?xml version="1.0" encoding="utf-8"?>
<workout_file>
  <author>Coach Claude</author>
  <name>${name}</name>
  <description>${description ?? ""}</description>
  <sportType>bike</sportType>
  <workout>
${xmlSteps}
  </workout>
</workout_file>`;
}

// ── Tool 4: Workout einplanen ────────────────────────────────
server.tool(
  "create_planned_workout",
  "Plant ein Workout im intervals.icu Kalender. Rad-Workouts aus der Bibliothek via zwo_file_path (absoluter Pfad zur .zwo-Datei), dynamisch via workout_steps, oder Lauf/Kraft via Description-Format.",
  {
    date: z.string().describe("Datum YYYY-MM-DD"),
    type: z.enum(["Ride", "Run", "WeightTraining", "Other"]).describe("Aktivitätstyp"),
    name: z.string().describe("Name des Workouts"),
    description: z.string().optional().describe("Freitext-Beschreibung"),
    fueling_note: z.string().optional().describe("Fueling-Hinweis als separate Note im Kalender, z.B. '⛽ 40g/h Malto\\n🍽 Frühstück 90min vorher'. Wird als eigenes NOTE-Event am gleichen Tag angelegt."),
    duration_secs: z.number().optional().describe("Gesamtdauer in Sekunden"),
    tss: z.number().optional().describe("Geplanter TSS"),
    zwo_file_path: z.string().optional().describe("Absoluter Pfad zur .zwo-Datei aus der Workout-Library, z.B. '/Users/stefan/Documents/Claude Code/Coaching/Workout-Library/LIT-2h.zwo'. Wird server-seitig gelesen und als base64 hochgeladen – kein curl, kein API-Key im Skill nötig."),
    workout_steps: z.array(z.object({
      duration_secs: z.number().optional().describe("Dauer in Sekunden. Entfaellt, wenn distance_m gesetzt ist."),
      distance_m: z.number().optional().describe("Streckenlaenge in Metern statt Dauer (nur Lauf), z.B. 400 fuer einen 400er. intervals.icu rechnet die Zeit aus der Zielpace selbst aus."),
      power_pct: z.number().optional().describe("Zielwatt % FTP (Rad), z.B. 55"),
      power_pct_low: z.number().optional().describe("% FTP untere Grenze für Warmup/Cooldown"),
      power_pct_high: z.number().optional().describe("% FTP obere Grenze für Warmup/Cooldown"),
      pace_pct: z.number().optional().describe("% Schwellenpace (Lauf), z.B. 100 für Schwelle"),
      pace_pct_low: z.number().optional().describe("% Schwellenpace untere Grenze (Lauf), z.B. 70 für leicht"),
      pace_pct_high: z.number().optional().describe("% Schwellenpace obere Grenze (Lauf), z.B. 80 für Einlaufen"),
      warmup: z.boolean().optional(),
      cooldown: z.boolean().optional(),
      reps: z.number().optional().describe("Wiederholungen für Intervallblock"),
      steps: z.array(z.object({
        duration_secs: z.number().optional(),
        distance_m: z.number().optional(),
        power_pct: z.number().optional(),
        pace_pct: z.number().optional(),
        pace_pct_low: z.number().optional(),
        pace_pct_high: z.number().optional(),
      })).optional().describe("Schritte innerhalb Intervallblock"),
      text: z.string().optional(),
    })).optional(),
  },
  async ({ date, type, name, description, fueling_note, duration_secs, tss, zwo_file_path, workout_steps }) => {

    // Hilfsfunktion: Fueling-Note als separates Event anlegen
    async function createFuelingNote(noteText) {
      await apiFetch("/events", {
        method: "POST",
        body: JSON.stringify({
          start_date_local: `${date}T00:00:00`,
          type: "Note",
          category: "NOTE",
          name: `⛽ Fueling – ${name}`,
          description: noteText,
          show_as_note: true,
        }),
      });
    }

    // Rad-Workouts: .zwo-Bibliotheksdatei via Pfad (kein curl, kein API-Key im Skill)
    if (type === "Ride" && zwo_file_path) {
      const fileBytes = readFileSync(zwo_file_path);
      const b64 = fileBytes.toString("base64");
      const payload = [{
        start_date_local: `${date}T00:00:00`,
        type: "Ride",
        category: "WORKOUT",
        name,
        description: description ?? "",
        filename: zwo_file_path.split("/").pop(),
        file_contents_base64: b64,
      }];
      if (tss) payload[0].icu_training_load = tss;
      if (duration_secs) payload[0].moving_time = duration_secs;

      const url = `https://intervals.icu/api/v1/athlete/${ATHLETE_ID}/events/bulk?upsert=true`;
      const res = await fetch(url, {
        method: "POST",
        headers: { Authorization: AUTH, "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const result = await res.json();
      if (fueling_note) await createFuelingNote(fueling_note);
      return {
        content: [{ type: "text", text: `✅ Bibliotheks-Workout hochgeladen (${zwo_file_path.split("/").pop()}) · ID: ${result[0]?.id}\nzoneTimes: ${result[0]?.workout_doc?.zoneTimes ? "✅" : "❌"}${fueling_note ? "\n📝 Fueling-Note angelegt" : ""}` }],
      };
    }

    // Rad-Workouts: dynamisch via workout_steps → buildZwo
    if (type === "Ride" && workout_steps?.length) {
      const zwoXml = buildZwo(name, description, workout_steps);
      const b64 = Buffer.from(zwoXml).toString("base64");
      const payload = [{
        start_date_local: `${date}T00:00:00`,
        type: "Ride",
        category: "WORKOUT",
        name,
        description: description ?? "",
        filename: `${name.replace(/[^a-z0-9]/gi, "_")}.zwo`,
        file_contents_base64: b64,
      }];
      if (tss) payload[0].icu_training_load = tss;

      const url = `https://intervals.icu/api/v1/athlete/${ATHLETE_ID}/events/bulk?upsert=true`;
      const res = await fetch(url, {
        method: "POST",
        headers: { Authorization: AUTH, "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const result = await res.json();
      if (fueling_note) await createFuelingNote(fueling_note);
      return {
        content: [{ type: "text", text: `✅ Rad-Workout mit .zwo-Struktur erstellt (ID: ${result[0]?.id})\nzoneTimes: ${result[0]?.workout_doc?.zoneTimes ? "✅" : "❌"}${fueling_note ? "\n📝 Fueling-Note angelegt" : ""}` }],
      };
    }

    // Lauf: workout_steps → "- NUMm LOW-HIGH% Pace" Format
    // intervals.icu parsed diesen Text automatisch zu workout_doc Steps → visuelle Balken + COROS ✅
    if (type === "Run" && workout_steps?.length) {
      // Schrittlaenge. Zwei Fallen im Textformat von intervals.icu:
      //  - "m" heisst MINUTEN, nicht Meter: "- 400m" wird zu 400min (24000s).
      //    Distanzen muessen deshalb in km geschrieben werden: 400m -> "0.4km".
      //  - Dauern wurden vorher auf ganze Minuten gerundet (Math.round(s/60)),
      //    90s Trabpause wurde so zu 120s. Jetzt: glatte Minuten als "Nm",
      //    alles andere als "Ns".
      const amount = st => (st.distance_m != null
        ? `${+(st.distance_m / 1000).toFixed(3)}km`
        : (st.duration_secs % 60 === 0 ? `${st.duration_secs / 60}m` : `${st.duration_secs}s`));
      const lines = workout_steps.flatMap(s => {
        if (s.reps && s.steps) {
          const inner = s.steps.map(sub => {
            const pct = sub.pace_pct_high
              ? `${sub.pace_pct_low ?? sub.pace_pct}-${sub.pace_pct_high}% Pace`
              : `${sub.pace_pct ?? sub.pace_pct_low ?? 100}% Pace`;
            return `- ${amount(sub)} ${pct}`;
          });
          return Array(s.reps).fill(inner).flat();
        }
        const pct = s.pace_pct_high
          ? `${s.pace_pct_low ?? s.pace_pct}-${s.pace_pct_high}% Pace`
          : `${s.pace_pct ?? s.pace_pct_low ?? 75}% Pace`;
        return [`- ${amount(s)} ${pct}`];
      });

      const autoDesc = lines.join("\n");
      const hasDistanceStep = workout_steps.some(s =>
        s.distance_m != null || (s.steps ?? []).some(sub => sub.distance_m != null));
      const totalDuration = workout_steps.reduce((acc, s) => {
        if (s.reps && s.steps) return acc + s.steps.reduce((a, sub) => a + (sub.duration_secs ?? 0), 0) * s.reps;
        return acc + (s.duration_secs ?? 0);
      }, 0);

      const payload = {
        start_date_local: `${date}T00:00:00`,
        type: "Run",
        category: "WORKOUT",
        name,
        description: description ? `${sanitizeProse(description)}\n\n${autoDesc}` : autoDesc,
      };
      // Bei Distanz-Schritten kennen wir die Dauer nicht - intervals.icu
      // leitet sie aus der Zielpace ab. Dann nichts vorgeben.
      const mt = duration_secs ?? (hasDistanceStep ? null : totalDuration);
      if (mt) payload.moving_time = mt;
      if (tss) payload.icu_training_load = tss;

      const result = await apiFetch("/events", { method: "POST", body: JSON.stringify(payload) });
      if (fueling_note) await createFuelingNote(fueling_note);
      return {
        content: [{ type: "text", text: `✅ Lauf-Workout erstellt (ID: ${result.id})\nStruktur: ${lines.length} Schritte → visuelle Balken + COROS${fueling_note ? "\n📝 Fueling-Note angelegt" : ""}` }],
      };
    }

    // Kraft/Sonstiges: Description-Format
    const payload = {
      start_date_local: `${date}T00:00:00`,
      type,
      category: "WORKOUT",
      name,
      description: description ?? "",
      workout_doc: {},
    };
    if (duration_secs) payload.moving_time = duration_secs;
    if (tss) payload.icu_training_load = tss;

    const result = await apiFetch("/events", { method: "POST", body: JSON.stringify(payload) });
    if (fueling_note) await createFuelingNote(fueling_note);
    return {
      content: [{ type: "text", text: `✅ Workout erstellt (ID: ${result.id})${fueling_note ? "\n📝 Fueling-Note angelegt" : ""}` }],
    };
  }
);

// ── Tool 5: .zwo Datei generieren ───────────────────────────
server.tool(
  "generate_zwo",
  "Generiert eine .zwo Datei für ein Rad-Workout. Die Datei kann in intervals.icu via Drag & Drop importiert werden und zeigt dann die farbige Workout-Struktur.",
  {
    name: z.string().describe("Workout-Name"),
    description: z.string().optional().describe("Beschreibung"),
    steps: z.array(z.object({
      type: z.enum(["warmup", "steady", "cooldown", "interval", "recovery", "ramp"]),
      duration_secs: z.number(),
      power_pct: z.number().optional().describe("Zielwatt in % FTP (z.B. 55 für 55%)"),
      power_pct_start: z.number().optional().describe("Startwatt % FTP für Ramp"),
      power_pct_end: z.number().optional().describe("Endwatt % FTP für Ramp"),
      text: z.string().optional(),
    })),
    output_path: z.string().optional().describe("Speicherpfad (default: ~/Downloads/<name>.zwo)"),
  },
  async ({ name, description, steps, output_path }) => {
    const { writeFileSync } = await import("fs");
    const { homedir } = await import("os");
    const { join } = await import("path");

    const xmlSteps = steps.map(s => {
      const pct = (v) => (v / 100).toFixed(3);
      if (s.type === "warmup") {
        return `    <Warmup Duration="${s.duration_secs}" PowerLow="${pct(s.power_pct_start ?? 40)}" PowerHigh="${pct(s.power_pct_end ?? s.power_pct ?? 55)}">${s.text ? `\n      <textevent timeoffset="0" message="${s.text}"/>` : ""}\n    </Warmup>`;
      } else if (s.type === "cooldown") {
        return `    <Cooldown Duration="${s.duration_secs}" PowerLow="${pct(s.power_pct_start ?? s.power_pct ?? 55)}" PowerHigh="${pct(s.power_pct_end ?? 40)}">${s.text ? `\n      <textevent timeoffset="0" message="${s.text}"/>` : ""}\n    </Cooldown>`;
      } else if (s.type === "ramp") {
        return `    <Ramp Duration="${s.duration_secs}" PowerLow="${pct(s.power_pct_start ?? 40)}" PowerHigh="${pct(s.power_pct_end ?? 80)}">${s.text ? `\n      <textevent timeoffset="0" message="${s.text}"/>` : ""}\n    </Ramp>`;
      } else {
        const pwr = pct(s.power_pct ?? 55);
        const tag = s.type === "recovery" ? "FreeRide" : "SteadyState";
        return `    <${tag} Duration="${s.duration_secs}" Power="${pwr}">${s.text ? `\n      <textevent timeoffset="0" message="${s.text}"/>` : ""}\n    </${tag}>`;
      }
    }).join("\n");

    const xml = `<?xml version="1.0" encoding="utf-8"?>
<workout_file>
  <author>Coach Claude</author>
  <name>${name}</name>
  <description>${description ?? ""}</description>
  <sportType>bike</sportType>
  <workout>
${xmlSteps}
  </workout>
</workout_file>`;

    const safeName = name.replace(/[^a-z0-9äöüß\-_]/gi, "_");
    const filePath = output_path ?? join(homedir(), "Downloads", `${safeName}.zwo`);
    writeFileSync(filePath, xml, "utf8");

    return {
      content: [{
        type: "text",
        text: `✅ .zwo Datei gespeichert: ${filePath}\n\nImport in intervals.icu: Workouts → + → Datei hochladen (oder Drag & Drop)`,
      }],
    };
  }
);

// ── Tool 6: Event löschen ────────────────────────────────────
server.tool(
  "delete_event",
  "Löscht ein geplantes Event aus dem intervals.icu Kalender anhand der Event-ID.",
  {
    event_id: z.string().describe("Die ID des zu löschenden Events"),
  },
  async ({ event_id }) => {
    const url = `https://intervals.icu/api/v1/athlete/${ATHLETE_ID}/events/${event_id}`;
    const res = await fetch(url, {
      method: "DELETE",
      headers: { Authorization: AUTH },
    });
    if (!res.ok) throw new Error(`Delete failed: ${res.status}`);
    return {
      content: [{ type: "text", text: `✅ Event ${event_id} gelöscht.` }],
    };
  }
);

// ── Tool 7: Zonen-Analyse ────────────────────────────────────
server.tool(
  "get_activity_zones",
  "Zonen-Analyse abgeschlossener Aktivitäten: Zeit in jeder Powerzone (Z1-Z7) und HF-Zone. Für Wochen-Review und Trainingsqualität.",
  {
    days: z.number().optional().describe("Wie viele Tage zurückschauen (default: 7)"),
  },
  async ({ days = 7 }) => {
    const oldest = daysAgo(days);
    const data = await apiFetch(`/activities?oldest=${oldest}&newest=${today()}`);

    if (!data.length) return { content: [{ type: "text", text: "Keine Aktivitäten gefunden." }] };

    const powerZoneNames = ["Z1 Erholung", "Z2 Ausdauer", "Z3 Tempo", "Z4 Schwelle", "Z5 VO2max", "Z6 Anaerob", "Z7 Sprint"];
    const hrZoneNames = ["Z1 <60%", "Z2 60-70%", "Z3 70-80%", "Z4 80-90%", "Z5 >90%"];

    // icu_zone_times kann Array von Zahlen ODER Array von {id, secs}-Objekten sein
    function parseZoneTimes(raw, names) {
      if (!raw?.length) return [];
      return raw
        .filter(z => z.id !== "SS") // Sweetspot separat, keine eigene Zone
        .map((z, i) => {
          const secs = typeof z === "number" ? z : z.secs;
          const label = typeof z === "object" && z.id ? z.id : (names[i] ?? `Z${i + 1}`);
          return { zone: label, secs };
        });
    }

    const result = data.map(a => {
      const totalSecs = a.moving_time ?? 1;

      const powerZones = parseZoneTimes(a.icu_zone_times, powerZoneNames)
        .map(z => ({ zone: z.zone, min: Math.round(z.secs / 60), pct: Math.round(z.secs / totalSecs * 100) }))
        .filter(z => z.min > 0);

      const hrZones = parseZoneTimes(a.icu_hr_zone_times, hrZoneNames)
        .map(z => ({ zone: z.zone, min: Math.round(z.secs / 60), pct: Math.round(z.secs / totalSecs * 100) }))
        .filter(z => z.min > 0);

      return {
        datum: a.start_date_local?.split("T")[0],
        name: a.name,
        typ: a.type,
        dauer_min: Math.round(totalSecs / 60),
        tss_ist: a.icu_training_load,
        tss_soll: a.icu_planned_training_load ?? null,
        avg_watt: a.icu_weighted_avg_watts,
        avg_hf: a.average_heartrate,
        rpe: a.icu_rpe ?? null,
        power_zones: powerZones,
        hr_zones: hrZones,
      };
    });

    return { content: [{ type: "text", text: JSON.stringify(result, null, 2) }] };
  }
);

// ── Tool 8: Wochenrückblick ──────────────────────────────────
server.tool(
  "get_weekly_review",
  "Vollständiger Wochenrückblick: Geplante vs. absolvierte Einheiten, TSS-Bilanz, Zonen pro Session, HRV-Verlauf. Basis für Coach-Feedback.",
  {
    week_start: z.string().describe("Montag der Woche YYYY-MM-DD"),
  },
  async ({ week_start }) => {
    const start = new Date(week_start);
    const endDate = new Date(start);
    endDate.setDate(endDate.getDate() + 6);
    const endStr = endDate.toISOString().split("T")[0];

    const [events, activities, wellness] = await Promise.all([
      apiFetch(`/events?oldest=${week_start}&newest=${endStr}`),
      apiFetch(`/activities?oldest=${week_start}&newest=${endStr}`),
      apiFetch(`/wellness?oldest=${week_start}&newest=${endStr}`).then(applyCoros),
    ]);

    const workoutEvents = events.filter(e =>
      e.category === "WORKOUT" || ["Ride", "Run", "WeightTraining"].includes(e.type)
    );

    function parseZones(raw) {
      if (!raw?.length) return [];
      return raw
        .filter(z => typeof z === "number" || (z.id && z.id !== "SS"))
        .map((z, i) => ({
          zone: typeof z === "object" ? z.id : `Z${i + 1}`,
          secs: typeof z === "number" ? z : z.secs,
        }));
    }

    const activityDetails = activities.map(a => {
      const totalSecs = a.moving_time ?? 1;
      const powerZones = parseZones(a.icu_zone_times)
        .map(z => ({ zone: z.zone, min: Math.round(z.secs / 60), pct: Math.round(z.secs / totalSecs * 100) }))
        .filter(z => z.min > 0);

      return {
        id: a.id,
        datum: a.start_date_local?.split("T")[0],
        name: a.name,
        typ: a.type,
        dauer_min: Math.round(totalSecs / 60),
        tss: a.icu_training_load,
        avg_watt: a.icu_weighted_avg_watts,
        avg_hf: a.average_heartrate,
        power_zones: powerZones,
      };
    });

    const plannedByDay = {};
    workoutEvents.forEach(e => {
      const d = e.start_date_local?.split("T")[0];
      if (d) plannedByDay[d] = (plannedByDay[d] ?? []).concat({
        name: e.name, tss: e.icu_training_load, type: e.type,
      });
    });

    const actualByDay = {};
    activityDetails.forEach(a => {
      if (a.datum) actualByDay[a.datum] = (actualByDay[a.datum] ?? []).concat(a);
    });

    const plannedTSS = workoutEvents.reduce((s, e) => s + (e.icu_training_load ?? 0), 0);
    const actualTSS = activities.reduce((s, a) => s + (a.icu_training_load ?? 0), 0);

    const hrvTrend = wellness.map(w => ({
      datum: w.id,
      hrv: w.hrv,
      schlaf_h: w.sleepSecs ? (w.sleepSecs / 3600).toFixed(1) : null,
      ruhepuls: w.restingHR,
    }));

    // ── Polarisations-Monitor ─────────────────────────────────
    // Nur Rad-Aktivitäten (haben verlässliche Power-Zonen via icu_zone_times)
    let totalLowSecs = 0, totalMidSecs = 0, totalHighSecs = 0;
    const rideActivities = activities.filter(a => a.type === "Ride" || a.type === "VirtualRide");

    rideActivities.forEach(a => {
      const zones = parseZones(a.icu_zone_times);
      zones.forEach(z => {
        const num = parseInt(z.zone.replace("Z", ""), 10);
        if (num <= 2)       totalLowSecs  += z.secs;
        else if (num === 3) totalMidSecs  += z.secs;
        else if (num >= 4)  totalHighSecs += z.secs;
      });
    });

    const totalZoneSecs = totalLowSecs + totalMidSecs + totalHighSecs;
    let polarisation = null;
    if (totalZoneSecs > 0) {
      const pctLow  = Math.round(totalLowSecs  / totalZoneSecs * 100);
      const pctMid  = Math.round(totalMidSecs  / totalZoneSecs * 100);
      const pctHigh = Math.round(totalHighSecs / totalZoneSecs * 100);
      // Polarisations-Index: Z1-2 / (Z1-2 + Z4-7) × 100
      const pi = (totalLowSecs + totalHighSecs) > 0
        ? Math.round(totalLowSecs / (totalLowSecs + totalHighSecs) * 100)
        : null;

      const warnings = [];
      if (pctMid > 15) warnings.push(`⚠️ Sweetspot-Drift: Z3 = ${pctMid}% (Ziel: <15%) – LIT-Einheiten zu intensiv gefahren`);
      if (pi !== null && pi < 80) warnings.push(`⚠️ Polarisations-Index: ${pi}% (Ziel: ≥80%) – zu wenig echte Grundlage vs. Intensität`);

      polarisation = {
        basis: `${rideActivities.length} Rad-Einheiten`,
        zonen: {
          "Z1-Z2 (Low)":  `${pctLow}%  (${Math.round(totalLowSecs  / 60)} min)`,
          "Z3 (Moderate)": `${pctMid}%  (${Math.round(totalMidSecs  / 60)} min)`,
          "Z4-Z7 (High)":  `${pctHigh}% (${Math.round(totalHighSecs / 60)} min)`,
        },
        polarisations_index: pi !== null ? `${pi}% (Ziel: ≥80%)` : "n/a",
        status: warnings.length ? warnings : ["✅ Trainingsverteilung im grünen Bereich"],
      };
    } else {
      polarisation = { basis: "Keine Rad-Aktivitäten mit Zonen-Daten", status: [] };
    }

    return {
      content: [{
        type: "text",
        text: JSON.stringify({
          zeitraum: `${week_start} bis ${endStr}`,
          tss_soll: plannedTSS,
          tss_ist: actualTSS,
          tss_differenz: actualTSS - plannedTSS,
          einheiten_geplant: workoutEvents.length,
          einheiten_absolviert: activities.length,
          geplant_pro_tag: plannedByDay,
          absolviert_pro_tag: actualByDay,
          hrv_verlauf: hrvTrend,
          aktivitaeten_detail: activityDetails,
          polarisation,
        }, null, 2),
      }],
    };
  }
);

// ── Hilfsfunktionen: Readiness-Score ────────────────────────
function _avg(arr) { return arr.reduce((a, b) => a + b, 0) / arr.length; }
function _stdDev(arr) {
  const m = _avg(arr);
  return Math.sqrt(arr.reduce((s, v) => s + (v - m) ** 2, 0) / arr.length);
}

// ── Readiness ──
// Morgendlicher Erholungszustand aus Körpersignalen + Gefühl. TSB zählt bewusst
// NICHT mit (Lastmodell, keine Messung) – er fließt nur in detectPattern() ein.
// HRV und Ruhepuls schwanken täglich stark → 70 % 7-Tage-Schnitt gegen den
// 30-Tage-Normalbereich, 30 % heutiger Wert. Nur echte Ausreißer
// (HRV < −2,5 SD, Ruhepuls > +7 bpm) erzwingen sofort Rot (Score ≤ 45).
// Gleiche Logik im Dashboard: generate.py → readiness_breakdown().
const READINESS_WEIGHTS = { hrv: 35, ruhepuls: 20, schlaf: 20, gefuehl: 25 };
const READINESS_BASELINE_DAYS = 30;
const READINESS_FLAG_CAP = 45;

const tierHrv = z => z >= 0.5 ? 100 : z >= 0 ? 90 : z >= -0.5 ? 75 : z >= -1 ? 60 : z >= -2 ? 30 : 0;
const tierRhr = d => d <= -2 ? 100 : d <= 0 ? 85 : d <= 2 ? 65 : d <= 4 ? 35 : 0;
const tierSleep = h => h >= 8 ? 100 : h >= 7.5 ? 85 : h >= 7 ? 70 : h >= 6.5 ? 50 : h >= 5.5 ? 25 : 0;
const fmtSigned = v => `${v >= 0 ? "+" : ""}${v.toFixed(1)}`;

// history: chronologische Wellness-Einträge, letzter Eintrag = bewerteter Tag.
// Gibt score, ampel, empfehlung, komponenten und interne _meta zurück.
function computeReadiness(history) {
  const today    = history[history.length - 1] ?? {};
  const baseline = history.slice(-READINESS_BASELINE_DAYS - 1, -1);
  const last7    = history.slice(-7);
  const parts = {};
  const details = {};
  let flag = null, hrvDiffSDs = 0, hrDiff = 0;

  // HRV
  const hrvBase = baseline.map(d => d.hrv).filter(Boolean);
  const hrv7    = last7.map(d => d.hrv).filter(Boolean);
  details.hrv = "Keine HRV-Daten / zu wenig Baseline";
  if (hrvBase.length >= 5 && hrv7.length) {
    const mean = _avg(hrvBase), sd = Math.max(_stdDev(hrvBase), 1);
    const avg7 = _avg(hrv7);
    // 7-Tage-Schnitt gegen den vollen Normalbereich (wie COROS) – ein auf SD/2
    // geschärfter Trend machte Werte im COROS-Normalbereich zu 30 Punkten
    const trend = tierHrv((avg7 - mean) / sd);
    if (today.hrv) {
      hrvDiffSDs = (today.hrv - mean) / sd;
      parts.hrv = Math.round(0.7 * trend + 0.3 * tierHrv(hrvDiffSDs));
      if (hrvDiffSDs < -2.5) flag = "HRV stark unter Normalbereich";
      details.hrv = `heute ${today.hrv} ms (${fmtSigned(hrvDiffSDs)} SD) · 7d-Ø ${avg7.toFixed(1)} · Normal ${Math.round(mean - sd)}–${Math.round(mean + sd)}`;
    } else {
      parts.hrv = trend;
      details.hrv = `heute keine HRV · 7d-Ø ${avg7.toFixed(1)} · Normal ${Math.round(mean - sd)}–${Math.round(mean + sd)}`;
    }
  }

  // Ruhepuls
  const rhrBase = baseline.map(d => d.restingHR).filter(Boolean);
  const rhr7    = last7.map(d => d.restingHR).filter(Boolean);
  details.ruhepuls = "Keine Ruhepuls-Daten / zu wenig Baseline";
  if (rhrBase.length >= 5 && rhr7.length) {
    const mean = _avg(rhrBase), avg7 = _avg(rhr7);
    const trend = tierRhr(avg7 - mean);
    if (today.restingHR) {
      hrDiff = today.restingHR - mean;
      parts.ruhepuls = Math.round(0.7 * trend + 0.3 * tierRhr(hrDiff));
      if (hrDiff > 7) flag = flag ?? "Ruhepuls deutlich erhöht";
      details.ruhepuls = `heute ${today.restingHR} bpm (${fmtSigned(hrDiff)} vs. 30d-Ø ${mean.toFixed(1)}) · 7d-Ø ${avg7.toFixed(1)}`;
    } else {
      parts.ruhepuls = trend;
      details.ruhepuls = `heute kein Ruhepuls · 7d-Ø ${avg7.toFixed(1)} vs. 30d-Ø ${mean.toFixed(1)}`;
    }
  }

  // Schlaf: letzte Nacht + Schnitt der letzten 3 Nächte
  const sleep3 = history.slice(-3).map(d => d.sleepSecs).filter(Boolean).map(s => s / 3600);
  details.schlaf = "Keine Schlafdaten";
  if (sleep3.length) {
    const hours = today.sleepSecs ? 0.5 * today.sleepSecs / 3600 + 0.5 * _avg(sleep3) : _avg(sleep3);
    let pts = tierSleep(hours);
    // intervals.icu sleepQuality: 1=Sehr gut … 4=Schlecht
    if (today.sleepQuality != null) pts = Math.round(0.6 * pts + 0.4 * (5 - today.sleepQuality) / 4 * 100);
    parts.schlaf = pts;
    details.schlaf = `${hours.toFixed(1)}h gewichtet (heute + 3-Nächte-Ø)` +
      (today.sleepQuality != null ? ` · Qualität ${today.sleepQuality}/4` : "");
  }

  const weighted = keys => {
    const avail = keys.filter(k => parts[k] != null);
    if (!avail.length) return null;
    const w = avail.reduce((s, k) => s + READINESS_WEIGHTS[k], 0);
    return Math.round(avail.reduce((s, k) => s + parts[k] * READINESS_WEIGHTS[k], 0) / w);
  };

  let score_obj = weighted(["hrv", "ruhepuls", "schlaf"]);
  const subResult = computeSubjective([today]);
  const score_sub = subResult?.score ?? null;
  if (score_sub != null) parts.gefuehl = score_sub;
  let score = weighted(["hrv", "ruhepuls", "schlaf", "gefuehl"]) ?? 0;

  if (flag) {
    score = Math.min(score, READINESS_FLAG_CAP);
    if (score_obj != null) score_obj = Math.min(score_obj, READINESS_FLAG_CAP);
  }

  let ampel, empfehlung;
  if (subResult?.verletzung_flag === "🚨 Verletzt") {
    score = 0;
    ampel = "🔴";
    empfehlung = "🚨 Verletzt – Training pausieren bis zur Erholung.";
  } else if (score >= 80) {
    ampel = "🟢"; empfehlung = "Voll trainieren – alle Einheiten wie geplant.";
  } else if (score >= 60) {
    ampel = "🟡"; empfehlung = "Planmäßig trainieren, gut beobachten.";
  } else if (score >= 40) {
    ampel = "🟡"; empfehlung = "Intensität −20% reduzieren, Volumen optional kürzen.";
  } else {
    ampel = "🔴"; empfehlung = "Nur LIT oder Ruhetag – Erholung priorisieren.";
  }
  if (flag && ampel !== "🔴") ampel = "🔴";
  if (flag) empfehlung = `⚠️ ${flag} – ${empfehlung}`;

  const tsb = today.ctl && today.atl ? today.ctl - today.atl : null;
  const komp = k => parts[k] != null ? { punkte: parts[k], max: 100, gewicht: READINESS_WEIGHTS[k], detail: details[k] } : null;

  return {
    score,
    score_obj,
    score_sub,
    ampel,
    empfehlung,
    warnsignal: flag,
    verletzung_flag: subResult?.verletzung_flag ?? null,
    komponenten: {
      hrv:      komp("hrv"),
      ruhepuls: komp("ruhepuls"),
      schlaf:   komp("schlaf"),
      tsb_info: tsb !== null ? `TSB ${tsb.toFixed(1)} – nicht im Score, nur für Muster-Erkennung` : null,
    },
    komponenten_subjektiv: subResult?.komponenten ?? null,
    _meta: { hrvDiffSDs, hrDiff, tsbVal: tsb, sleepPts: parts.schlaf ?? null },
  };
}

function computeSubjective(data) {
  if (!data?.length) return null;
  const latest = data[data.length - 1];
  const fatigue  = latest.fatigue  ?? null;
  const soreness = latest.soreness ?? null;
  const stress   = latest.stress   ?? null;
  const injury   = latest.injury   ?? null;

  if (fatigue == null && soreness == null && stress == null && injury == null) return null;

  const subPts = (value, maxPts) =>
    value != null ? Math.round(((5 - value) / 4) * maxPts) : null;

  const FATIGUE_LABELS  = ["Niedrig", "Durchschn.", "Hoch", "Extrem"];
  const MUSCLE_LABELS   = ["Niedrig", "Durchschn.", "Hoch", "Extrem"];
  const STRESS_LABELS   = ["Niedrig", "Durchschn.", "Hoch", "Extrem"];
  const INJURY_LABELS   = ["Keine ✅", "Niggle", "Schlecht", "Verletzt"];

  let verletzungFlag = null;
  if (injury === 4) verletzungFlag = "🚨 Verletzt";
  else if (injury === 3) verletzungFlag = "⚠️ Schlecht";
  else if (injury === 2) verletzungFlag = "Niggle";

  let fatiguePts  = subPts(fatigue,  35);
  let musclePts   = subPts(soreness, 25);
  let stressPts   = subPts(stress,   25);
  let injuryPts   = subPts(injury,   15);
  if (injury === 3) injuryPts = Math.round(injuryPts / 2);
  if (injury === 4) injuryPts = 0;

  const fields = [
    { pts: fatiguePts, max: 35 },
    { pts: musclePts,  max: 25 },
    { pts: stressPts,  max: 25 },
    { pts: injuryPts,  max: 15 },
  ].filter(f => f.pts != null);

  const totalPts = fields.reduce((s, f) => s + f.pts, 0);
  const totalMax = fields.reduce((s, f) => s + f.max, 0);
  const score = injury === 4 ? 0 : (totalMax > 0 ? Math.round(totalPts / totalMax * 100) : null);

  return {
    score,
    verletzung_flag: verletzungFlag,
    komponenten: {
      ermuedung:   fatiguePts != null ? { punkte: fatiguePts, max: 35, detail: `${FATIGUE_LABELS[fatigue - 1]} (${fatigue}/4)` }   : null,
      muskelkater: musclePts  != null ? { punkte: musclePts,  max: 25, detail: `${MUSCLE_LABELS[soreness - 1]} (${soreness}/4)` } : null,
      stress:      stressPts  != null ? { punkte: stressPts,  max: 25, detail: `${STRESS_LABELS[stress - 1]} (${stress}/4)` }     : null,
      verletzung:  injuryPts  != null ? { punkte: injuryPts,  max: 15, detail: `${INJURY_LABELS[injury - 1]}` }                   : null,
    },
  };
}

// Erkennt Muster: Normal / Trainings-Ermüdung / Krank-Risiko
function detectPattern(meta) {
  const { hrvDiffSDs, hrDiff, tsbVal } = meta;
  // Krank-Risiko: HRV stark supprimiert UND Ruhepuls deutlich erhöht
  // Unterschied zu Ermüdung: Ermüdung zeigt meist nur TSB-Absenkung ohne starke HR-HRV-Kombination
  if (hrvDiffSDs < -1.5 && hrDiff > 5) {
    return {
      muster: "🔴 Krank-Risiko",
      hinweis: "HRV stark supprimiert + Ruhepuls deutlich erhöht – klassisches Infekt-Muster. Keine Belastung, komplette Pause. Unterschied zu Ermüdung: Trainingsfatigue normalisiert sich nach 1–2 Ruhetagen; bleibt der Score niedrig, ist ein Infekt wahrscheinlicher.",
    };
  }
  // Trainings-Ermüdung: hohe akkumulierte Last ohne akute Infekt-Marker
  if (tsbVal !== null && tsbVal < -15 && hrvDiffSDs > -2) {
    return {
      muster: "🟡 Trainings-Ermüdung",
      hinweis: "Hohe akkumulierte Last (TSB niedrig), keine Krank-Indikatoren. 1–2 Regenerationstage genügen für Erholung.",
    };
  }
  return { muster: "🟢 Normal", hinweis: null };
}

// Workout-Anpassungs-Empfehlungen basierend auf Score + geplantem Workout
function suggestWorkoutMods(score, plannedEvents) {
  const workouts = (plannedEvents ?? []).filter(e =>
    ["WORKOUT", "RACE"].includes(e.category) &&
    ["Ride", "Run", "WeightTraining", "VirtualRide"].includes(e.type)
  );
  if (!workouts.length) return null;

  return workouts.map(w => {
    const name = w.name ?? "";
    const isHIT  = /HIT|VO2|IE_|HITdec/i.test(name);
    const isSwSp = /SwSp|Sweetspot/i.test(name);
    const isKA   = /\bKA\b/i.test(name);
    const isMIT  = /MIT|Over.Under/i.test(name);
    const isLIT  = /LIT/i.test(name);

    let empfehlung;
    if (score >= 80) {
      empfehlung = "✅ Wie geplant";
    } else if (score >= 60) {
      empfehlung = isHIT
        ? "✅ Wie geplant – erstes Intervall als Test: RPE > 8 schon früh → letzten Satz streichen"
        : "✅ Wie geplant";
    } else if (score >= 40) {
      if (isHIT)       empfehlung = "⚠️ Sätze auf 2/3 reduzieren (z.B. 4×4 → 3×4), Intensität halten";
      else if (isSwSp) empfehlung = "⚠️ Ein Intervall weniger, Watt halten";
      else if (isKA)   empfehlung = "⚠️ Auf kürzere KA-Variante wechseln (z.B. 3×10 statt 4×10)";
      else if (isMIT)  empfehlung = "⚠️ Auf SwSp-Niveau reduzieren (~88% FTP statt 101%)";
      else if (isLIT)  empfehlung = "✅ LIT ideal bei diesem Score – wie geplant";
      else             empfehlung = "⚠️ Intensität −20%, Dauer optional −30min";
    } else {
      empfehlung = isLIT
        ? "⚠️ LIT auf 1h kürzen oder Ruhetag"
        : "🔴 Ersetzen durch LIT-1h oder komplette Pause";
    }
    return { workout: name, typ: w.type, empfehlung };
  });
}

// ── Tool 9: Readiness Score ──────────────────────────────────
server.tool(
  "get_readiness_score",
  "Readiness-Score (0–100) aus HRV- und Ruhepuls-Trend (7d-Schnitt vs. 30d-Normalbereich), Schlaf und Gefühl (TSB zählt nicht mit). Erkennt Krank-Risiko vs. Trainings-Ermüdung, gibt konkrete Workout-Modifikationen für geplante Einheiten und zeigt 7/30-Tage-Verlauf.",
  {
    datum: z.string().optional().describe("Datum für Workout-Check YYYY-MM-DD (default: heute)"),
  },
  async ({ datum }) => {
    const checkDate = datum ?? today();

    // 30 Tage Verlauf + 30 Tage Baseline davor + Puffer
    const oldest = new Date(`${checkDate}T12:00:00Z`);
    oldest.setUTCDate(oldest.getUTCDate() - (2 * READINESS_BASELINE_DAYS + 7));
    const [wellnessAll, plannedEvents] = await Promise.all([
      apiFetch(`/wellness?oldest=${oldest.toISOString().split("T")[0]}&newest=${checkDate}`).then(applyCoros),
      apiFetch(`/events?oldest=${checkDate}&newest=${checkDate}`),
    ]);

    if (!wellnessAll.length) return { content: [{ type: "text", text: "Keine Wellness-Daten gefunden." }] };

    const { score, score_obj, score_sub, ampel, empfehlung, warnsignal, verletzung_flag,
        komponenten, komponenten_subjektiv, _meta } = computeReadiness(wellnessAll);
    const { muster, hinweis } = detectPattern(_meta);
    const workout_empfehlungen = suggestWorkoutMods(score, plannedEvents);

    // ── Verlauf: Score der letzten 30 Tage, jeder Tag mit seiner eigenen Historie ──
    // (identisch zum Tages-Score und zur Dashboard-Sparkline)
    const verlauf = wellnessAll.map((_, i) => {
      if (i < wellnessAll.length - 30) return null;
      const r = computeReadiness(wellnessAll.slice(0, i + 1));
      return { datum: wellnessAll[i].id, score: r.score, ampel: r.ampel };
    }).filter(Boolean);

    const verlauf7  = verlauf.slice(-7);
    const verlauf30 = verlauf;

    // Trend-Richtung aus letzten 7 Tagen
    let trendRichtung = "stabil";
    if (verlauf7.length >= 4) {
      const first = _avg(verlauf7.slice(0, 3).map(v => v.score));
      const last  = _avg(verlauf7.slice(-3).map(v => v.score));
      if (last - first >  8) trendRichtung = "steigend ↑";
      if (last - first < -8) trendRichtung = "fallend ↓";
    }

    return {
      content: [{
        type: "text",
        text: JSON.stringify({
          datum: checkDate,
          score,
          score_obj,
          score_sub,
          ampel,
          empfehlung,
          warnsignal,
          verletzung_flag,
          muster,
          muster_hinweis: hinweis,
          workout_empfehlungen,
          komponenten,
          komponenten_subjektiv,
          trend: {
            richtung_7d: trendRichtung,
            verlauf_7d:  verlauf7,
            verlauf_30d: verlauf30,
          },
        }, null, 2),
      }],
    };
  }
);

// ── Tool 6 (Wellness): Zeitraum ──────────────────────────────
server.tool(
  "get_wellness_range",
  "Wellness-Daten (HRV, CTL, ATL, Schlaf, Gewicht) für einen bestimmten Zeitraum – für Trend-Analyse.",
  {
    oldest: z.string().describe("Startdatum YYYY-MM-DD"),
    newest: z.string().describe("Enddatum YYYY-MM-DD"),
  },
  async ({ oldest, newest }) => {
    const data = applyCoros(await apiFetch(`/wellness?oldest=${oldest}&newest=${newest}`));
    const simplified = data.map(d => ({
      datum: d.id,
      ctl: d.ctl?.toFixed(1),
      atl: d.atl?.toFixed(1),
      tsb: d.ctl && d.atl ? (d.ctl - d.atl).toFixed(1) : null,
      hrv: d.hrv,
      ruhepuls: d.restingHR,
      schlaf_h: d.sleepSecs ? (d.sleepSecs / 3600).toFixed(1) : null,
      schlaf_qualitaet: d.sleepQuality ?? null,
      gewicht: d.weight ?? null,
      ermuedung:   d.fatigue  ?? null,
      muskelkater: d.soreness ?? null,
      stress:      d.stress   ?? null,
      verletzung:  d.injury   ?? null,
      schritte: d.steps,
    }));
    return {
      content: [{ type: "text", text: JSON.stringify(simplified, null, 2) }],
    };
  }
);

// ── Tool: Power-Kurve All-Time Bestwerte ─────────────────────
server.tool(
  "get_power_curve",
  "All-Time Power-Bestwerte für Rad: 3min, 10min, 20min. Für PR-Erkennung im Coach-Skill (Check B). Liefert Watt + Datum je Dauer.",
  {},
  async () => {
    const data = await apiFetch("/power-curves?type=Ride&curves=all");
    const entries = data.list ?? data;
    const curve =
      entries.find(c => c.id === "all") ??
      entries.find(c => c.id === "1y") ??
      entries[0];
    if (!curve) return { content: [{ type: "text", text: "[]" }] };

    const secs  = curve.secs  ?? [];
    const watts = curve.watts ?? [];
    const wkg   = curve.watts_per_kg ?? [];
    const dates = curve.date ?? [];

    const targets = [
      { s: 180,  label: "3min"  },
      { s: 600,  label: "10min" },
      { s: 1200, label: "20min" },
    ];

    const result = targets.map(({ s, label }) => {
      const idx = secs.indexOf(s);
      if (idx === -1) return { label, watts: null, wkg: null, datum: null };
      return {
        label,
        watts: watts[idx] ?? null,
        wkg:   wkg[idx] != null ? Math.round(wkg[idx] * 100) / 100 : null,
        datum: dates[idx] ?? null,
      };
    });

    return { content: [{ type: "text", text: JSON.stringify(result, null, 2) }] };
  }
);

// ── Tool: Pace-Kurve All-Time Lauf-Bestwerte ─────────────────
server.tool(
  "get_pace_curve",
  "All-Time Lauf-Bestwerte für 1,5km, 5km und 10km. Für Distanz-PR-Erkennung im Coach-Skill (Check C). Liefert Bestzeit in Sekunden + Pace je Distanz.",
  {},
  async () => {
    const DISTANCES = [1500, 5000, 10000];
    const distParam = DISTANCES.join(",");
    const data = await apiFetch(`/pace-curves?type=Run&curves=all&distances=${distParam}`);
    const curves = data.list ?? (Array.isArray(data) ? data : []);
    const curve =
      curves.find(c => c.id === "all") ??
      curves.find(c => c.id === "1y") ??
      curves[0];
    if (!curve) return { content: [{ type: "text", text: "[]" }] };

    const distList = curve.distance ?? curve.distances ?? curve.m ?? [];
    const secsList = curve.values   ?? curve.secs ?? [];
    const dates    = curve.date ?? [];

    const targets = [
      { m: 1500,  label: "1,5km" },
      { m: 5000,  label: "5km"   },
      { m: 10000, label: "10km"  },
    ];

    const result = targets.map(({ m, label }) => {
      const idx = distList.indexOf(m);
      if (idx === -1) return { label, zeit_secs: null, pace_min_km: null, datum: null };
      const s = secsList[idx];
      if (s == null) return { label, zeit_secs: null, pace_min_km: null, datum: null };
      const paceSecs = s / (m / 1000);
      const pm = Math.floor(paceSecs / 60);
      const ps = String(Math.round(paceSecs % 60)).padStart(2, "0");
      const hh = Math.floor(s / 3600);
      const mm = String(Math.floor((s % 3600) / 60)).padStart(2, "0");
      const ss = String(s % 60).padStart(2, "0");
      const zeit = hh > 0 ? `${hh}:${mm}:${ss}` : `${Math.floor(s / 60)}:${ss}`;
      return {
        label,
        zeit_secs:   s,
        zeit:        zeit,
        pace_min_km: `${pm}:${ps}/km`,
        datum:       dates[idx] ?? null,
      };
    });

    return { content: [{ type: "text", text: JSON.stringify(result, null, 2) }] };
  }
);

// ── Start ────────────────────────────────────────────────────
const transport = new StdioServerTransport();
await server.connect(transport);
