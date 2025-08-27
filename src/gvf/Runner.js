<script src="https://cdn.jsdelivr.net/npm/jszip@3.10.1/dist/jszip.min.js"></script>
<video id="player" playsinline muted></video>
<script>
async function loadGVF(url) {
  const resp = await fetch(url);
  const buf = await resp.arrayBuffer();
  const zip = await JSZip.loadAsync(buf);

  const manifest = JSON.parse(await zip.file("manifest.json").async("string"));
  const map = new Map(); // angle -> blobURL

  for (const v of manifest.videos) {
    const file = zip.file(v.src);
    if (!file) continue;
    const blob = await file.async("blob");
    const url = URL.createObjectURL(new Blob([blob], { type: v.mime || "video/mp4" }));
    map.set(v.angle, url);
  }

  const player = document.getElementById("player");
  const choose = (deg) => {
    // snap to nearest available angle
    const angles = [...map.keys()].sort((a,b)=>a-b);
    let best = angles[0], bestd = 999;
    for (const a of angles) {
      const d = Math.min(Math.abs(deg - a), 360 - Math.abs(deg - a)); // circular distance
      if (d < bestd) { bestd = d; best = a; }
    }
    if (player.dataset.angle != best) {
      const wasPlaying = !player.paused && !player.ended;
      const t = player.currentTime; // keep time if clips are aligned
      player.src = map.get(best);
      player.dataset.angle = best;
      player.loop = !!manifest.loop;
      player.autoplay = !!manifest.autoplay;
      player.onloadedmetadata = () => {
        try { player.currentTime = Math.min(t, player.duration || t); } catch {}
        if (wasPlaying || manifest.autoplay) player.play().catch(()=>{});
      };
    }
  };

  // initialize
  choose(manifest.default_angle || 0);

  window.addEventListener("deviceorientation", (e) => {
    const alpha = (e.alpha ?? 0); // 0–360
    choose(alpha);
  });
}

loadGVF("set.gvf");
</script>
