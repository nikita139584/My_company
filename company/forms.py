
from django import forms

from .models import (
    Department,
    Employee,
    Client,
    Project,
    Task
)


class StyledModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control'
            })


class DepartmentForm(StyledModelForm):
    class Meta:
        model = Department
        fields = ['name', 'description', 'location']
        labels = {
            'name': 'Название отдела',
            'description': 'Описание',
            'location': 'Местоположение',
        }


class EmployeeForm(StyledModelForm):
    class Meta:
        model = Employee
        fields = [
            'first_name',
            'last_name',
            'email',
            'position',
            'department'
        ]
        labels = {
            'first_name': 'Имя',
            'last_name': 'Фамилия',
            'email': 'Email',
            'position': 'Должность',
            'department': 'Отдел',
        }


class ClientForm(StyledModelForm):
    class Meta:
        model = Client
        fields = [
            'company_name',
            'contact_person',
            'email',
            'phone'
        ]
        labels = {
            'company_name': 'Название компании',
            'contact_person': 'Контактное лицо',
            'email': 'Email',
            'phone': 'Телефон',
        }


class ProjectForm(StyledModelForm):
    class Meta:
        model = Project
        fields = [
            'title',
            'description',
            'start_date',
            'end_date',
            'client'
        ]
        labels = {
            'title': 'Название проекта',
            'description': 'Описание',
            'start_date': 'Дата начала',
            'end_date': 'Дата окончания',
            'client': 'Клиент',
        }
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }


class TaskForm(StyledModelForm):
    class Meta:
        model = Task
        fields = [
            'title',
            'status',
            'due_date',
            'project',
            'assigned_to'
        ]
        labels = {
            'title': 'Название задачи',
            'status': 'Статус',
            'due_date': 'Срок выполнения',
            'project': 'Проект',
            'assigned_to': 'Ответственный сотрудник',
        }
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }
