from django.db import models

# Create your models here.
# 1.Personal Information Only
class PersonalInformation(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    fathers_first_name = models.CharField(max_length=100)
    fathers_last_name = models.CharField(max_length=100)
    mothers_first_name = models.CharField(max_length=100)
    mothers_last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=20)
    residential_address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    zip_code = models.CharField(max_length=20)
    region = models.CharField(max_length=100)

    def __str__(self):
        return f"Personal: {self.first_name} {self.last_name}"


# 2.Bank Account Full Form
class BankAccountInformation(models.Model):
    # Personal Section
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    fathers_first_name = models.CharField(max_length=100)
    fathers_last_name = models.CharField(max_length=100)
    mothers_first_name = models.CharField(max_length=100)
    mothers_last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=20)
    residential_address = models.TextField()
    city = models.CharField(max_length=100)
    region = models.CharField(max_length=100)
    zip_code = models.CharField(max_length=20)
    phone = models.CharField(max_length=15)
    email = models.EmailField()

    # Bank Section
    name_of_bank = models.CharField(max_length=150)
    account_type = models.CharField(max_length=50)
    account_number = models.CharField(max_length=50)
    ifsc_code = models.CharField(max_length=20)
    branch = models.CharField(max_length=100)
    branch_address = models.TextField()
    branch_city = models.CharField(max_length=100)
    branch_state = models.CharField(max_length=100)
    branch_zip_code = models.CharField(max_length=20)

    def __str__(self):
        return f"Bank: {self.first_name} - {self.name_of_bank}"