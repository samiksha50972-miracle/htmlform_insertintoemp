from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
from app.models import *

def insertdept(request):
    if request.method=='POST':
        dno=request.POST['deptno']
        dname=request.POST['dname']
        dloc=request.POST['dloc']
        TDO=Dept.objects.get_or_create(deptno=dno,dname=dname,dloc=dloc)
        if TDO[1]:
            return HttpResponse('Dept obj creted')
        else:
            return HttpResponse('Dept obj present')


    return render(request,'insertdept.html')


def insertemp(request):
    if request.method=='POST':
        empno=request.POST['empno']
        ename=request.POST['ename']
        job=request.POST['job']
        hiredate=request.POST['hiredate']
        sal=request.POST['sal']
        comm=request.POST['comm']
        if comm:
            co=comm
        else:
            co=None    
        mgr=request.POST['mgr']
        deptno=request.POST['deptno']
        DNO=Dept.objects.get(deptno=deptno)
        if mgr:
            test=Emp.objects.filter(empno=mgr)
            if test:
                MNO=test[0]
            else:
                MNO=None    

            

        else:
            MNO=None    
        TEO=Emp.objects.get_or_create(deptno=DNO,mgr=MNO,empno=empno,ename=ename,job=job,hiredate=hiredate,sal=sal,comm=co)
        if TEO[1]:
            return HttpResponse('Emp obj creted')
        else:
            return HttpResponse('Emp obj present')




    DO=Dept.objects.all()
    EO=Emp.objects.all()


    return render(request,'insertemp.html',{'DO':DO,'EO':EO})