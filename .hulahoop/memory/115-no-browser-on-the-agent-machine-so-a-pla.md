# No browser on the agent machine, so a plan gate that needs someone to look at the app can only be met by a person

project gotcha

Checked in a reviewer checkout: no chromium/firefox/google-chrome on PATH, none built in /nix/store (only *.drv patches and a firefox source drv), no playwright/puppeteer in apps/desktop/node_modules/.bin and no ~/.cache/ms-playwright. jsdom does no layout, so stylesheet-text tests are the only CSS guard available here. A plan whose "Done when" includes "check it in the app" cannot be closed by an agent: the reviewer should ask the person (they answer "ok, we can pass it, I will test it manually") instead of sending it back to a developer who can do nothing more.
