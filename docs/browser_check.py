import os
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
import django
django.setup()
from django.core.management import call_command
from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from playwright.sync_api import sync_playwright, expect
from website.models import ContactEnquiry, QuoteRequest

class BrowserChecks(StaticLiveServerTestCase):
    def setUp(self):
        call_command("seed_projects", verbosity=0)

    def test_browser(self):
        with sync_playwright() as p:
            browser = p.chromium.launch(channel='msedge', headless=True)
            page = browser.new_page(reduced_motion='reduce')
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            for width in (1440, 768, 390):
                page.set_viewport_size({'width': width, 'height': 900})
                for route in ('', 'about/', 'services/', 'projects/', 'project-detail/', 'contact/', 'request-a-quote/'):
                    page.goto(self.live_server_url + '/' + route)
                    self.assertEqual(page.locator('h1').count(), 1)
                    self.assertTrue(page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
                    page.screenshot(path=f'docs/screenshots/{width}-{route.strip("/") or "home"}.png', full_page=True)
            for route, fields, model in [
                ('contact/', dict(name='Browser sample', email='browser@example.com', subject='Test', message='Sample enquiry'), ContactEnquiry),
                ('request-a-quote/', dict(name='Browser sample', email='browser@example.com', phone='1234567890', project_type='other', project_location='Sample town', project_description='Sample project'), QuoteRequest),
            ]:
                page.goto(self.live_server_url + '/' + route)
                if route == 'contact/':
                    page.get_by_role('button', name='Send an enquiry', exact=True).click()
                    page.locator('dialog button[type=submit]').click()
                    page.get_by_text('Please correct the highlighted fields.').wait_for()
                    self.assertTrue(page.locator('#contact-name').evaluate('(el) => el === document.activeElement'))
                for name, value in fields.items():
                    field = page.locator('[name="' + name + '"]')
                    if name == 'project_type':
                        field.select_option(value)
                    else:
                        field.fill(value)
                if route == 'contact/':
                    button = page.locator('dialog button[type=submit]')
                    page.route('**/contact/', lambda route: route.abort())
                    button.click()
                    expect(button).to_have_text('Try again')
                    self.assertEqual(page.locator('#contact-name').input_value(), 'Browser sample')
                    page.unroute('**/contact/')
                    page.evaluate("""() => {
                        const originalFetch = window.fetch;
                        window.fetch = async (...args) => {
                            await new Promise(resolve => { window.releaseSubmission = resolve; });
                            return originalFetch(...args);
                        };
                    }""")
                    button.click()
                    expect(button).to_have_attribute('data-state', 'loading')
                    expect(button).to_be_disabled()
                    page.evaluate('window.releaseSubmission()')
                    expect(button).to_have_text('Sent successfully')
                    expect(button).to_be_disabled()
                    page.locator('.enquiry-close').click()
                    page.get_by_role('button', name='Send an enquiry', exact=True).click()
                    expect(button).to_have_text('Submit enquiry')
                    expect(button).to_be_enabled()
                    self.assertEqual(page.locator('#contact-name').input_value(), '')
                    page.locator('.enquiry-close').click()
                else:
                    page.locator('button[type=submit]').click()
                page.get_by_text('Thank you. We have received your submission.').wait_for()
            page.goto(self.live_server_url + '/about/')
            link = page.locator('a[href="/contact/"]').first
            link.click()
            page.locator('dialog #contact-name').wait_for()
            self.assertTrue(page.locator('#contact-name').evaluate('(el) => el === document.activeElement'))
            page.screenshot(path='docs/screenshots/390-enquiry-modal.png', full_page=True)
            page.keyboard.press('Escape')
            self.assertFalse(page.locator('dialog').evaluate('(el) => el.open'))
            self.assertTrue(link.evaluate('(el) => el === document.activeElement'))
            self.assertEqual(errors, [])
            browser.close()

        for model in (ContactEnquiry, QuoteRequest):
            self.assertEqual(model.objects.filter(email='browser@example.com').count(), 1)
