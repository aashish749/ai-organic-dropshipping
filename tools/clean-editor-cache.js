// Frees the Hub editor's local video cache (browser OPFS + IndexedDB on organichub.agency).
// Keeps the editor projects of the Hub videos in KEEP, deletes every other cached project.
// Deleted projects just re-download their clips from the Hub when opened again.
// Run in a tab on https://organichub.agency (DevTools console, or AppleScript "execute javascript").
// DRY = true only reports; set false to delete. Result lands in window.__cleanResult.
(async (DRY) => {
  const KEEP = new Set([
    // Door Cover
    519, 533, 534, 537, 543, 544, 545, 546, 547, 548, 549, 550, 551, 552, 553, 554, 555, 556,
    557, 558, 559, 560, 561, 562, 563, 564, 565, 567, 568, 569, 570,
    // Green Monster shoes
    497, 498, 501, 502, 503, 505, 514, 539, 540, 541,
  ].map(String));
  const MAP_KEY = "organic-hub-editor:projects";
  const out = { dry: DRY, kept: [], deleted: [], keptBytes: 0, freedBytes: 0, errors: [] };
  try {
    const map = JSON.parse(localStorage.getItem(MAP_KEY) ?? "{}");
    const keepPids = new Set();
    for (const [key, v] of Object.entries(map)) {
      const m = /^video:(\d+)/.exec(key);
      if (m && KEEP.has(m[1])) keepPids.add(v.projectId);
    }
    const root = await navigator.storage.getDirectory();
    const dirSize = async (dir) => {
      let n = 0;
      for await (const [, h] of dir.entries()) n += h.kind === "file" ? (await h.getFile()).size : await dirSize(h);
      return n;
    };
    for await (const [name, h] of root.entries()) {
      const m = /^media-files-(.+)$/.exec(name);
      if (!m || h.kind !== "directory") continue;
      const pid = m[1];
      const size = await dirSize(h);
      const videoKey = Object.keys(map).find((k) => map[k].projectId === pid) ?? null;
      if (keepPids.has(pid)) { out.kept.push({ pid, videoKey, size }); out.keptBytes += size; continue; }
      out.deleted.push({ pid, videoKey, size }); out.freedBytes += size;
      if (DRY) continue;
      try {
        await root.removeEntry(name, { recursive: true });
        await new Promise((r) => { const q = indexedDB.deleteDatabase(`video-editor-media-${pid}`); q.onsuccess = q.onerror = q.onblocked = r; });
        await new Promise((r) => {
          const o = indexedDB.open("video-editor-projects", 1);
          o.onsuccess = () => { try { const tx = o.result.transaction(["projects"], "readwrite"); tx.objectStore("projects").delete(pid); tx.oncomplete = tx.onerror = () => { o.result.close(); r(); }; } catch { r(); } };
          o.onerror = r;
        });
        if (videoKey) delete map[videoKey];
      } catch (e) { out.errors.push(`${pid}: ${e}`); }
    }
    if (!DRY) localStorage.setItem(MAP_KEY, JSON.stringify(map));
  } catch (e) { out.errors.push(String(e)); }
  const gb = (b) => (b / 1e9).toFixed(2) + " GB";
  out.summary = `${DRY ? "would free" : "freed"} ${gb(out.freedBytes)} (${out.deleted.length} projects), kept ${gb(out.keptBytes)} (${out.kept.length} projects)`;
  window.__cleanResult = JSON.stringify(out);
  console.log(out.summary, out);
})(true);
