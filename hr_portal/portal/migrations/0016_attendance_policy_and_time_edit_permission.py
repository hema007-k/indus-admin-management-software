# Generated for the attendance effective-start date and restricted In/Out time editing.
import datetime
from django.db import migrations, models


def create_attendance_policy(apps, schema_editor):
    AttendancePolicy = apps.get_model("portal", "AttendancePolicy")
    AttendancePolicy.objects.get_or_create(pk=1, defaults={"start_date": datetime.date(2026, 12, 1)})


class Migration(migrations.Migration):
    dependencies = [("portal", "0015_v16c_medical_insurance")]

    operations = [
        migrations.AddField(
            model_name="employee",
            name="can_edit_attendance_times",
            field=models.BooleanField(default=False, help_text="Edit employees' In Time and Out Time only"),
        ),
        migrations.CreateModel(
            name="AttendancePolicy",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("start_date", models.DateField(default=datetime.date(2026, 12, 1), verbose_name="Attendance start date")),
            ],
            options={"verbose_name": "Attendance policy", "verbose_name_plural": "Attendance policy"},
        ),
        migrations.RunPython(create_attendance_policy, migrations.RunPython.noop),
    ]
