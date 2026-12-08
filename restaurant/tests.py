import shutil
import tempfile

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Category, MenuItem, SiteSettings

MEDIA = tempfile.mkdtemp()
# 1×1 GIF, чтобы не тащить картинки в тесты
PIXEL = b'GIF89a\x01\x00\x01\x00\x80\x00\x00\x00\x00\x00\xff\xff\xff!\xf9\x04\x01\x00\x00\x00\x00,\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02D\x01\x00;'


@override_settings(MEDIA_ROOT=MEDIA)
class PagesTest(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(MEDIA, ignore_errors=True)

    def test_empty_site_shows_demo_content(self):
        for name in ('index', 'qr_menu'):
            self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_menu_from_admin(self):
        cat = Category.objects.create(name='Горячее', slug='hot')
        MenuItem.objects.create(category=cat, name='Бешбармак', price=650, is_week_special=True,
                                image=SimpleUploadedFile('b.gif', PIXEL, content_type='image/gif'))
        MenuItem.objects.create(category=cat, name='Скрытое блюдо', price=1, is_active=False,
                                image=SimpleUploadedFile('c.gif', PIXEL, content_type='image/gif'))
        r = self.client.get(reverse('index'))
        self.assertContains(r, 'Бешбармак')
        self.assertContains(r, 'Горячее')

    def test_site_settings_is_single_row(self):
        SiteSettings.objects.create(phone='1')
        SiteSettings.objects.create(phone='2')
        self.assertEqual(SiteSettings.objects.count(), 1)
        self.assertEqual(SiteSettings.objects.get().phone, '2')
