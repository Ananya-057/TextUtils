# I have created this website Ananya
# CODE FOR URL AND VIEWS UNDERSTANDING
from django.http import HttpResponse
from django.shortcuts import render

def ex1(request):
    return HttpResponse('''<h1>Harry</h1>
                          <a href= "https://www.youtube.com/watch?v=AepgWsROO4k&list=PLu0W_9lII9ah7DDtYtflgwMwpT3xmjXY9&index=7">Django Playlist Code with Harry </a>
                          <br>
                          <a href= "https://prepinsta.com/">Prepinsta for Aptitude </a>
                          <br>
                          <a href= "https://www.indiabix.com/"> India BIX aptitude </a>
                          <br>
                          <a href= "https://www.geeksforgeeks.org/python/python-exercises-practice-questions-and-solutions/"> Python exercise solving GEEKS FOR GEEKS </a>''')

    # def index(request):
    # return HttpResponse('''<h1>Harry</h1>
    #                        <a href= "https://www.youtube.com/watch?v=AepgWsROO4k&list=PLu0W_9lII9ah7DDtYtflgwMwpT3xmjXY9&index=7">Django Playlist Code with Harry </a>
    #                        <br>
    #                        <a href= "https://prepinsta.com/">Prepinsta for Aptitude </a>
    #                        <br>
    #                        <a href= "https://www.indiabix.com/"> India BIX aptitude </a>
    #                        <br>
    #                        <a href= "https://www.geeksforgeeks.org/python/python-exercises-practice-questions-and-solutions/"> Python exercise solving GEEKS FOR GEEKS </a>''')
# def about(request):
#     return HttpResponse("About  Ananya")
# def show(request):
#     with open("1.txt","r+") as f :
#          data=f.read()
#     return HttpResponse(data)

def index (request):
    # params ={'name':'Harry','Place':'USA'}
    return render(request,'index.html')
    # return HttpResponse("Home")

def analyze(request):
    # Get the text
    djtext=request.POST.get('text','default')

    # Check Checkbox values
    removepunc = request.POST.get('removepunc','off')
    fullcaps = request.POST.get('fullcaps', 'off')
    newlineremover = request.POST.get('newlineremover', 'off')
    extraspaceremover = request.POST.get('extraspaceremover', 'off')
    charcount = request.POST.get('charcount', 'off')
    # print(removepunc)
    # print(djtext)

    # Check which checkbox is on
    if removepunc == 'on':
    # analyzed =djtext
       punctuation ='''!()~`=+_-[]{};:'"\,<>./?@#$%^&*'''
       analyzed = ""
       for char in djtext:
        if char not in punctuation:
            analyzed += char
        # print(djtext)

       params ={'purpose':'Removed Punctuations', 'analyzed_text':analyzed}
       djtext = analyzed
    # Analyse the text

       # return render(request,'analyze.html',params)
    # return HttpResponse("remove punc")

    if fullcaps == 'on':
        analyzed =""
        for char in djtext:
            analyzed+= char.upper()
        params = {'purpose': 'Changed to uppercase', 'analyzed_text': analyzed}
        djtext = analyzed


        # return render(request, 'analyze.html', params)

    if newlineremover == 'on':
        analyzed = ""
        for char in djtext:
            if char !="\n" and char !="\r":
                analyzed += char

        params = {'purpose': 'New line removed', 'analyzed_text': analyzed}
        djtext = analyzed
        # return render(request, 'analyze.html', params)

    if extraspaceremover == 'on':
        analyzed = ""
        for index,char in enumerate(djtext):
            if index== len(djtext)-1:
                analyzed+=char
            elif djtext[index] ==" " and djtext[index+1]==" ":
                pass
            else:
                analyzed += char

        params = {'purpose': 'Extra space removed', 'analyzed_text': analyzed}
        djtext = analyzed

        # return render(request, 'analyze.html', params)

    elif charcount == 'on':
        words = djtext.split()
        total=0
        for word in words:
            total+=len(word)
        params = {'purpose': 'Characters are counted', 'analyzed_text': total}
        return render(request, 'analyze.html', params)

        # return render(request,'analyze.html',params)
    if (removepunc != 'on' and newlineremover != 'on' and extraspaceremover != 'on' and fullcaps != 'on'):
          return HttpResponse("Please select any operation and try again ")
    # else:
    #     return HttpResponse("Error")
    return render(request,'analyze.html',params)
# def removepunc(request):
#     # Ge the text
#     djtext=request.GET.get('text','default')
#     print(djtext)
#     # Analyse the text
#     return HttpResponse("remove punc")
# def capfirst(request):
#     return HttpResponse("capitalize first")
# def newlineremove(request):
#     return HttpResponse("Remove new line ")
# def spaceremove(request):
#     return HttpResponse(" Remove space <a href ='/'>back</a>")
# def charcount(request):
#     return HttpResponse("Count characters")