// Bundles js/hero.js with the self-hosted three.js and Lenis into one minified file (js/hero.min.js).
import { build } from 'esbuild';   // npm i esbuild, then: node tools/bundle.mjs . js/hero.js  (or js/mascot.js)
import path from 'path';
const site = process.argv[2];
const map = { plugin: { name: 'vendor', setup(b) {
  b.onResolve({ filter: /^three$/ }, () => ({ path: path.join(site, 'vendor/three/build/three.module.js') }));
  b.onResolve({ filter: /^three\/addons\// }, a => ({ path: path.join(site, 'vendor/three', a.path.slice('three/'.length)) }));
  b.onResolve({ filter: /^lenis$/ }, () => ({ path: path.join(site, 'vendor/lenis/lenis.mjs') }));
} } };
const r = await build({ entryPoints: [path.join(site, process.argv[3] || 'js/hero.js')], bundle: true, format: 'esm', minify: true, target: 'es2022',
  outfile: path.join(site, (process.argv[3] || 'js/hero.js').replace(/\.js$/, '.min.js')), plugins: [map.plugin], legalComments: 'eof', metafile: true, logLevel: 'warning' });
console.log('bytes', Object.values(r.metafile.outputs)[0].bytes);
