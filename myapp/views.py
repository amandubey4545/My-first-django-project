from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import PersonalInformation, BankAccountInformation

# Create your views here.

def home(request):
    return render(request,'index.html')

def page_two(request):
    return render(request,'index2.html')

def page_three(request):
    return render(request,'index3.html')

def page_four(request):
    return render(request,'index4.html')

def page_five(request):
    if request.method == "POST":
        return redirect('page_six')

    return render(request, 'index5.html')


def page_six(request):
    if request.method == "POST":
        request.session['pending_personal_data'] = {
            'first_name': request.POST.get('first_name'),
            'last_name': request.POST.get('last_name'),
            'fathers_first_name': request.POST.get('fathers_first_name'),
            'fathers_last_name': request.POST.get('fathers_last_name'),
            'mothers_first_name': request.POST.get('mothers_first_name'),
            'mothers_last_name': request.POST.get('mothers_last_name'),
            'date_of_birth': request.POST.get('date_of_birth'),
            'gender': request.POST.get('gender'),
            'residential_address': request.POST.get('residential_address'),
            'city': request.POST.get('city'),
            'state': request.POST.get('state'),
            'zip_code': request.POST.get('zip_code'),
            'region': request.POST.get('region'),
        }
        request.session['pending_bank_data'] = {
            'first_name': request.POST.get('first_name'),
            'last_name': request.POST.get('last_name'),
            'fathers_first_name': request.POST.get('fathers_first_name'),
            'fathers_last_name': request.POST.get('fathers_last_name'),
            'mothers_first_name': request.POST.get('mothers_first_name'),
            'mothers_last_name': request.POST.get('mothers_last_name'),
            'date_of_birth': request.POST.get('date_of_birth'),
            'gender': request.POST.get('gender'),
            'residential_address': request.POST.get('residential_address'),
            'city': request.POST.get('city'),
            'region': request.POST.get('region'),
            'zip_code': request.POST.get('zip_code'),
            'phone': request.POST.get('phone'),
            'email': request.POST.get('email'),
            'name_of_bank': request.POST.get('name_of_bank'),
            'account_type': request.POST.get('account_type'),
            'account_number': request.POST.get('account_number'),
            'ifsc_code': request.POST.get('ifsc_code'),
            'branch': request.POST.get('branch'),
            'branch_address': request.POST.get('branch_address'),
            'branch_city': request.POST.get('branch_city'),
            'branch_state': request.POST.get('branch_state'),
            'branch_zip_code': request.POST.get('branch_zip_code'),
        }
        return redirect('page_seven')

    return render(request, 'index6.html')


def page_seven(request):
    if request.method == "POST":
        personal_data = {
            'first_name': request.POST.get('first_name'),
            'last_name': request.POST.get('last_name'),
            'fathers_first_name': request.POST.get('fathers_first_name'),
            'fathers_last_name': request.POST.get('fathers_last_name'),
            'mothers_first_name': request.POST.get('mothers_first_name'),
            'mothers_last_name': request.POST.get('mothers_last_name'),
            'date_of_birth': request.POST.get('date_of_birth'),
            'gender': request.POST.get('gender'),
            'residential_address': request.POST.get('residential_address'),
            'city': request.POST.get('city'),
            'state': request.POST.get('state'),
            'zip_code': request.POST.get('zip_code'),
            'region': request.POST.get('region'),
        }
        bank_data = {
            'first_name': request.POST.get('first_name'),
            'last_name': request.POST.get('last_name'),
            'fathers_first_name': request.POST.get('fathers_first_name'),
            'fathers_last_name': request.POST.get('fathers_last_name'),
            'mothers_first_name': request.POST.get('mothers_first_name'),
            'mothers_last_name': request.POST.get('mothers_last_name'),
            'date_of_birth': request.POST.get('date_of_birth'),
            'gender': request.POST.get('gender'),
            'residential_address': request.POST.get('residential_address'),
            'city': request.POST.get('city'),
            'region': request.POST.get('region'),
            'zip_code': request.POST.get('zip_code'),
            'phone': request.POST.get('phone'),
            'email': request.POST.get('email'),
            'name_of_bank': request.POST.get('name_of_bank'),
            'account_type': request.POST.get('account_type'),
            'account_number': request.POST.get('account_number'),
            'ifsc_code': request.POST.get('ifsc_code'),
            'branch': request.POST.get('branch'),
            'branch_address': request.POST.get('branch_address'),
            'branch_city': request.POST.get('branch_city'),
            'branch_state': request.POST.get('branch_state'),
            'branch_zip_code': request.POST.get('branch_zip_code'),
        }
        PersonalInformation.objects.create(
            first_name=personal_data['first_name'],
            last_name=personal_data['last_name'],
            fathers_first_name=personal_data['fathers_first_name'],
            fathers_last_name=personal_data['fathers_last_name'],
            mothers_first_name=personal_data['mothers_first_name'],
            mothers_last_name=personal_data['mothers_last_name'],
            date_of_birth=personal_data['date_of_birth'],
            gender=personal_data['gender'],
            residential_address=personal_data['residential_address'],
            city=personal_data['city'],
            state=personal_data['state'],
            zip_code=personal_data['zip_code'],
            region=personal_data['region'],
        )
        BankAccountInformation.objects.create(
            first_name=bank_data['first_name'],
            last_name=bank_data['last_name'],
            fathers_first_name=bank_data['fathers_first_name'],
            fathers_last_name=bank_data['fathers_last_name'],
            mothers_first_name=bank_data['mothers_first_name'],
            mothers_last_name=bank_data['mothers_last_name'],
            date_of_birth=bank_data['date_of_birth'],
            gender=bank_data['gender'],
            residential_address=bank_data['residential_address'],
            city=bank_data['city'],
            region=bank_data['region'],
            zip_code=bank_data['zip_code'],
            phone=bank_data['phone'],
            email=bank_data['email'],
            name_of_bank=bank_data['name_of_bank'],
            account_type=bank_data['account_type'],
            account_number=bank_data['account_number'],
            ifsc_code=bank_data['ifsc_code'],
            branch=bank_data['branch'],
            branch_address=bank_data['branch_address'],
            branch_city=bank_data['branch_city'],
            branch_state=bank_data['branch_state'],
            branch_zip_code=bank_data['branch_zip_code'],
        )
        request.session.pop('pending_personal_data', None)
        request.session.pop('pending_bank_data', None)
        return redirect('page_eight')

    personal_info = request.session.get('pending_personal_data')
    bank_info = request.session.get('pending_bank_data')

    if personal_info is None or bank_info is None:
        personal_info = PersonalInformation.objects.order_by('-id').first()
        bank_info = BankAccountInformation.objects.order_by('-id').first()
        if personal_info is None or bank_info is None:
            return redirect('page_six')

    return render(request, 'index7.html', {
        'personal_info': personal_info,
        'bank_info': bank_info,
    })


def page_eight(request):
    personal_info = PersonalInformation.objects.order_by('-id').first()
    bank_info = BankAccountInformation.objects.order_by('-id').first()
    return render(request, 'index8.html', {
        'personal_info': personal_info,
        'bank_info': bank_info,
    })

