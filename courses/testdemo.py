'''
Subject 1  - Python
  Course 1  -- Python Basic -- overview
    Module 1 -- OOPS --
      Content 1 (image)  -- Polymorphic
      Content 2 (text)
    Module 2  -- File Handling
      Content 3 (text)
      Content 4 (file)
      Content 5 (video)
Subject 2  - GCP
  Course 1  -- Big Query
    Module 1 -- Tables
      Content 1 (image)
      Content 2 (text)
    Module 2  -- Spark AI
      Content 3 (text)
      Content 4 (file)
      Content 5 (video)
'''
'''
Subject: Python
  └── Course: Django for Beginners (Sarthak)
        ├── Module: Django Setup  -- 1
        │     ├── Text: Welcome Note
        │     └── Video: Django Intro Vid
        └── Module: Django Models  --- 2
              └── File: Models PDF
            Module: Django Views  --- 3
              └── File: Models PDF

Subject: Data Science (Tanu)
  └── Course: Machine Learning Basics  --1
        ├── Module: ML Introduction
        │     └── Text: What is ML?
        └── Module: Linear Regression  --2
              └── Image: Regression Plot
'''

# Abstract Model

from django.db import models
class BaseContent(models.Model):
    title=models.CharField(max_length=100)
    created=models.DateTimeField(auto_now_add=True)
    class Meta:
        abstract=True
class Text(BaseContent):
    body=models.TextField()


# multi table Model Inheritance
# One to on field for the relationship
from django.db import models
class BaseContent(models.Model):
    title=models.CharField(max_length=100)
    created=models.DateTimeField(auto_now_add=True)
class Text(BaseContent):
    body=models.TextField()


# Proxy Model
from django.db import models
from django.utils import timezone

class BaseContent(models.Model):
    title=models.CharField(max_length=200)
    created=models.DateTimeField(auto_now_add=True)
class OrderedContent(BaseContent):
    class Meta:
        proxy=True
        ordering=['created']
    def created_delta(self):
        return timezone.now() - self.created



# query = { 'course': getattr(model_instance, 'course') }
# qs = qs.filter(course=<this course>)













