const puppeteer = require('puppeteer-extra');
const StealthPlugin = require('puppeteer-extra-plugin-stealth');
const fs = require('fs');

puppeteer.use(StealthPlugin());

(async () => {
  const wsEndpoint = process.argv[2];
  if (!wsEndpoint) process.exit(1);

  const browser = await puppeteer.connect({
    browserWSEndpoint: wsEndpoint
  });

  const pages = await browser.pages();
  const page = pages[pages.length - 1];

  console.log('READY');

  let captchaCaptured = false;

  page.on('response', async (response) => {
    const url = response.url();

    if (!captchaCaptured && url.includes('geo.captcha-delivery.com/captcha')) {
      const text = await response.text();
      fs.writeFileSync('captcha_response_.html', text, 'utf-8');

      captchaCaptured = true;
      console.log('CAPTCHA_DONE');
      return;
    }

    if (captchaCaptured && url.includes('geo.captcha-delivery.com/captcha/check')) {
      const text = await response.text();
      fs.writeFileSync('dome11_.json', text, 'utf-8');

      console.log('DOME_DONE');

      await browser.disconnect();
      process.exit(0);
    }
  });

  setTimeout(async () => {
    console.log('TIMEOUT');
    await browser.disconnect();
    process.exit(0);
  }, 120000);
})();
