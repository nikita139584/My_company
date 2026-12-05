
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import (
    Department,
    Employee,
    Client,
    Project,
    Task
)

from .forms import (
    DepartmentForm,
    EmployeeForm,
    ClientForm,
    ProjectForm,
    TaskForm
)


MODEL_CONFIG = {
    'department': (Department, DepartmentForm, 'Отдел'),
    'employee': (Employee, EmployeeForm, 'Сотрудник'),
    'client': (Client, ClientForm, 'Клиент'),
    'project': (Project, ProjectForm, 'Проект'),
    'task': (Task, TaskForm, 'Задача'),
}


@staff_member_required(login_url='/admin/login/')
def company_admin(request):

    create_forms = {
        key: form_class()
        for key, (model, form_class, label) in MODEL_CONFIG.items()
    }

    edit_type = request.GET.get('edit')
    edit_id = request.GET.get('item_id')
    edit_form = None

    if request.method == 'POST':

        action = request.POST.get('action')

        for key, (model, form_class, label) in MODEL_CONFIG.items():

            # СОЗДАНИЕ
            if action == f'create_{key}':

                form = form_class(request.POST)

                if form.is_valid():
                    form.save()

                    messages.success(
                        request,
                        f'{label} успешно добавлен!'
                    )

                    return redirect('company_admin')

                create_forms[key] = form
                break

            # РЕДАКТИРОВАНИЕ
            elif action == f'update_{key}':

                obj = get_object_or_404(
                    model,
                    id=request.POST.get('item_id')
                )

                form = form_class(
                    request.POST,
                    instance=obj
                )

                if form.is_valid():
                    form.save()

                    messages.success(
                        request,
                        f'{label} успешно обновлён!'
                    )

                    return redirect('company_admin')

                edit_type = key
                edit_id = obj.id
                edit_form = form
                break

            # УДАЛЕНИЕ
            elif action == f'delete_{key}':

                obj = get_object_or_404(
                    model,
                    id=request.POST.get('item_id')
                )

                obj.delete()

                messages.success(
                    request,
                    f'{label} успешно удалён!'
                )

                return redirect('company_admin')

    # ПОЛУЧЕНИЕ ОБЪЕКТА ДЛЯ РЕДАКТИРОВАНИЯ
    if edit_form is None and edit_type in MODEL_CONFIG and edit_id:

        model, form_class, label = MODEL_CONFIG[edit_type]

        obj = get_object_or_404(model, id=edit_id)

        edit_form = form_class(instance=obj)

    # ПОЛУЧЕНИЕ ДАННЫХ
    departments = Department.objects.all().order_by('-id')

    employees = Employee.objects.select_related(
        'department'
    ).all().order_by('-id')

    clients = Client.objects.all().order_by('-id')

    projects = Project.objects.select_related(
        'client'
    ).all().order_by('-id')

    tasks = Task.objects.select_related(
        'project',
        'assigned_to'
    ).all().order_by('-id')

    return render(request, 'admin_panel.html', {
        'create_forms': create_forms,

        'edit_type': edit_type,
        'edit_id': edit_id,
        'edit_form': edit_form,

        'departments': departments,
        'employees': employees,
        'clients': clients,
        'projects': projects,
        'tasks': tasks,
    })
