Source of the 3D views. Built files are committed in `src/`; nothing here is published.

- `configurator/main.js`: real 3D bi-fold doors in the configurator. Build with
  `npm i three@0.170.0 esbuild && npx esbuild main.js --bundle --minify --format=iife --outfile=../../src/assets/doors3d.js`
  then raise the `doors3d.js?v=` number in `build_design()` in `build.py`.
