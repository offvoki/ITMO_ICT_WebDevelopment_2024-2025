from django.contrib import admin
from .models import Assignment, Criteria, Submission, Review

admin.site.register(Assignment)
admin.site.register(Criteria)
admin.site.register(Submission)
admin.site.register(Review)