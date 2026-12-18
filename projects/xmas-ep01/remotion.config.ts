import {Config} from '@remotion/cli/config';
// Use the Chromium that ships with this machine; swap out if rendering elsewhere.
if (process.env.REMOTION_CHROMIUM) Config.setBrowserExecutable(process.env.REMOTION_CHROMIUM);
Config.setChromiumOpenGlRenderer('angle');
