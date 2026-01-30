from django.urls import path
from leave.views import *

urlpatterns=[
    path('apply/',apply_leave,name='apply_leave'),
    path('leave/',my_leaves,name='my_leaves'),
    path('view_leaves/',view_leaves,name='view_leaves'),
    path('approve/<int:id>/',approve_leave,name='approve_leave'),
    path('reject/<int:id>/',reject_leave,name='reject_leave')

]