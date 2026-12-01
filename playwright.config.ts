import { defineConfig, devices } from '@playwright/test';

const PORT = 4321;
// En local puedes apuntar a otro Chromium (p. ej. PW_CHROMIUM_PATH=/opt/pw-browsers/chromium/...).
const executablePath = process.env['PW_CHROMIUM_PATH'];

export default defineConfig({
  testDir: './tests',
  fullyParallel: true,
  forbidOnly: !!process.env['CI'],
  retries: process.env['CI'] ? 1 : 0,
  reporter: process.env['CI'] ? [['github'], ['list']] : 'list',
  use: {
    baseURL: `http://localhost:${PORT}`,
    trace: 'off',
    ...(executablePath ? { launchOptions: { executablePath } } : {}),
  },
  projects: [
    { name: 'desktop', use: { ...devices['Desktop Chrome'] } },
    { name: 'mobile', use: { ...devices['Pixel 7'] }, grep: /@mobile/ },
  ],
  // Se prueba el build real (dist/) con un servidor que imita a GitHub Pages.
  webServer: {
    command: `node tools/serve.mjs ${PORT}`,
    port: PORT,
    reuseExistingServer: !process.env['CI'],
    timeout: 60_000,
  },
});
