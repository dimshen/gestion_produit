from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("stock", "0003_movement_customer_movement_sale_unit_price_and_more"),
    ]

    operations = [
        migrations.AddField(
            model_name="movement",
            name="observations",
            field=models.TextField("observations", blank=True, default=""),
        ),
    ]
