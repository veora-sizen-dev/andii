// Emits official MaterialDynamicColors for a matrix of seeds/schemes as JSON.
const m = require('./mcu.cjs');
const seeds = ['#6750A4', '#00696D', '#C8A600', '#B3261E', '#2E7D32', '#1565C0', '#8E24AA', '#FF6F00', '#37474F', '#F5F5F5', '#00BCD4', '#E91E63'];
const roles = Object.keys(require('./spec2021.json').table.light);
const out = [];
for (const seed of seeds) {
  for (const isDark of [false, true]) {
    for (const contrast of [-1, -0.5, 0, 0.5, 1]) {
      const scheme = new m.SchemeTonalSpot(m.Hct.fromInt(m.argbFromHex(seed)), isDark, contrast, '2021');
      const colors = {};
      for (const role of roles) colors[role] = m.hexFromArgb(m.MaterialDynamicColors[role].getArgb(scheme));
      out.push({ seed, isDark, contrast, colors });
    }
  }
}
console.log(JSON.stringify(out));
