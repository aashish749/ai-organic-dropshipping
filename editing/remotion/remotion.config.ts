import {Config} from '@remotion/cli/config';
import os from 'node:os';

// Chrome can't start from a folder with spaces in its path ("Ai organic dropshipping"),
// so it lives in ~/.cache/remotion-chrome instead.
Config.setBrowserExecutable(`${os.homedir()}/.cache/remotion-chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell`);
Config.setVideoImageFormat('jpeg');
