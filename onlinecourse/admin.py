from django.contrib import admin
# Import all seven models
from .models import Course, Lesson, Instructor, Learner, Question, Choice, Submission


# ChoiceInline: edit choices on the same page as their question
class ChoiceInline(admin.StackedInline):
    model = Choice
    extra = 2


# QuestionInline: edit questions on the same page as their course
class QuestionInline(admin.StackedInline):
    model = Question
    extra = 2


# LessonInline: edit lessons on the same page as their course
class LessonInline(admin.StackedInline):
    model = Lesson
    extra = 5


# QuestionAdmin: a question page with its choices
class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]
    list_display = ['question_text', 'course', 'grade']


# CourseAdmin: a course page with its lessons and questions
class CourseAdmin(admin.ModelAdmin):
    fields = ['pub_date', 'name', 'description']
    inlines = [LessonInline, QuestionInline]


# LessonAdmin
class LessonAdmin(admin.ModelAdmin):
    fields = ['title', 'order', 'course', 'content']


# Register models
admin.site.register(Course, CourseAdmin)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Instructor)
admin.site.register(Learner)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)
admin.site.register(Submission)
