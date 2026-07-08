from django.db import models

# Create your models here.
class Dept(models.Model):
    deptno=models.IntegerField(primary_key=True)
    dname=models.CharField()
    dloc=models.CharField()



class Emp(models.Model):
        empno=models.IntegerField(primary_key=True)
        ename=models.CharField()
        sal=models.DecimalField(max_digits=10,decimal_places=2)
        job=models.CharField()
        deptno=models.ForeignKey(Dept,on_delete=models.CASCADE)
        hiredate=models.DateField()
        comm=models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True)
        mgr=models.ForeignKey('self',on_delete=models.CASCADE,null=True,blank=True)



