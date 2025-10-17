import os

from django.shortcuts import render
from django.views import View
from django.http import HttpResponse, JsonResponse
from django.utils.decorators import method_decorator

from .forms import CsvUploadForm
from .utils import handle_uploaded_file, rand_str, parse_csv, validate_row
from .decorators import conditional_csrf_exempt
from .models import UserModel, UserImportBatch


def home(req):
    return  render(req, 'index.html')

@method_decorator(conditional_csrf_exempt, name='dispatch')
class User(View):
    def get(self, req):
        users = UserModel.objects.only('id', 'name', 'email', 'age')
        users_list = [
            {
                'id': u.id,
                'name': u.name,
                'email': u.email,
                'age': u.age
            }
            for u in users
        ]
        return JsonResponse({'users': users_list}, safe=True)

    def post(self, req):
        form = CsvUploadForm(req.POST, req.FILES)
        if form.is_valid():
            file_name = rand_str()
            upload_dir = 'media/uploads/'
            os.makedirs(upload_dir, exist_ok=True)
            path = os.path.join(upload_dir, f"{file_name}.csv")
            handle_uploaded_file(req.FILES['file'], path)

            data = []
            processed_data = []
            valid_records  = 0
            rejected_records = 0

            if os.path.exists(path):
                data = parse_csv(path)

            batch_id = rand_str()

            batch_instance = UserImportBatch.objects.create(
                batch_id=batch_id,
                url=path
            )

            for row in data:
                validated_row = validate_row(row)
                processed_data.append(validated_row)
                if validated_row['valid']:
                    valid_records += 1
                    UserModel.objects.create(
                        name=validated_row['name'],
                        email=validated_row['email'],
                        age=validated_row['age'],
                        batch_id=batch_instance.id
                    )
                else:
                    rejected_records += 1

            return JsonResponse({
                'success': True,
                'valid' : valid_records,
                'rejected' : rejected_records,
                'data' : processed_data
            },status=200)

        return JsonResponse({
            'success': False,
            'errors': form.errors
        }, status=400)
