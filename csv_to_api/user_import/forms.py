from django import forms
import  os

class CsvUploadForm(forms.Form):
    file = forms.FileField()

    def clean_file(self):
        file = self.cleaned_data['file']
        ext = os.path.splitext(file.name)[1]
        valid_extensions = ['.csv']
        if ext.lower() not in valid_extensions:
            raise forms.ValidationError('Only .csv files are allowed')
        return file
