from django.db import migrations

# Editorial request (Nov 2026): "যুক্তরাজ্য-বাংলাদেশ" duplicated the separate UK
# and Bangladesh sections, and "অবকাঠামো" becomes the travel desk. Slugs are left
# alone so existing /category/… links keep working.
RENAMES = {
    "uk-bangladesh": ("Expat Success", "প্রবাসীর সফলতা"),
    "infrastructure": ("Travel", "ভ্রমণ"),
}


def forwards(apps, schema_editor):
    Section = apps.get_model("news", "Section")
    for slug, (name_en, name_bn) in RENAMES.items():
        Section.objects.filter(slug=slug).update(name_en=name_en, name_bn=name_bn)

    # Religion sits directly after Travel so it fills the slot beside it on the home page.
    travel = Section.objects.filter(slug="infrastructure").first()
    if travel:
        sort_order = travel.sort_order + 1
    else:
        last = Section.objects.order_by("-sort_order").first()
        sort_order = last.sort_order + 1 if last else 0
    Section.objects.get_or_create(
        slug="religion",
        defaults={"name_en": "Religion", "name_bn": "ধর্ম", "sort_order": sort_order},
    )


class Migration(migrations.Migration):

    dependencies = [
        ("news", "0016_advertisement"),
    ]

    operations = [
        migrations.RunPython(forwards, migrations.RunPython.noop),
    ]
