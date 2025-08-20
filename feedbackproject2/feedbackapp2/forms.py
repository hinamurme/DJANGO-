from django import forms

class FeedBack(forms.Form):
    name = forms.CharField()
    rollno = forms.IntegerField()
    email = forms.EmailField()
    feedback = forms.CharField(widget=forms.Textarea)

    def clean(self):
        print("Total Form Validation By Using Single Clean Method...")
        total_cleaned_data = super().clean()
        inputname = total_cleaned_data.get('name')
        inputrollno = total_cleaned_data.get('rollno')

        if inputname and inputname[0].lower() != 'd':
            raise forms.ValidationError('Name Should Start With d|D')

        if inputrollno is not None and inputrollno <= 0:
            raise forms.ValidationError('RollNo Should Be > 0')

        return total_cleaned_data


class SignupForms(forms.Form):
    name = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
    rpassword = forms.CharField(label='Reenter PassWord', widget=forms.PasswordInput)
    email = forms.EmailField()

    def clean(self):
        print("Total Form Validation By Using Single Clean Method...")
        total_clean_data = super().clean()
        pwd = total_clean_data.get('password')
        rpwd = total_clean_data.get('rpassword')

        if pwd and rpwd and pwd != rpwd:
            raise forms.ValidationError('Both Passwords Must Be Same')

        return total_clean_data
