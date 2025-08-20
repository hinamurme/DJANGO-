from django.shortcuts import render
# Create your views here.
def index(request):
    return render(request,'testApp/index.html')
def celeb(request):
    my_dict={'head_msg':'Welcome To Our HOME',
             'sub_msg1':'Thanks To You Came In Our Celebration',
             'sub_msg2':'Give Us Wishes',
             'sub_msg3':'Enjoy With Us',
             'photo':'images/img.jpg'}
    return render(request,'testApp/Celebration.html',context=my_dict)
def birth(request):
    my_dict={'head_msg':'Welcome To My Dogi BirthDay',
             'sub_msg1':'Thanks To You Came In Our Birthday',
             'sub_msg2':'Give Wishes For My Dogi',
             'sub_msg3':'Enjoy With Our Dogi'}
    return render(request,'testApp/Birth.html',context=my_dict)
def Food(request):
    my_dict={'head_msg':'Welcome To My Dogi BirthDay',
             'sub_msg1':'Thanks To You Came In Our Birthday',
             'sub_msg2':'Give Wishes For My Dogi',
             'sub_msg3':'Enjoy With Our Dogi'}
    return render(request,'testApp/food.html',context=my_dict)


