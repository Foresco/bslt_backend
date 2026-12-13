# Модуль формирования отчета Задание на командировку
from datetime import datetime
from docxtpl import DocxTemplate

from jsonserv.core.fileutils import get_report_template_path, get_temp_file_path, prepare_filename
from jsonserv.core.report import BaseReportClass
from jsonserv.community.models import Task


class ReportClass(BaseReportClass):
    template_name = "triptask.docx"

    def prepare_report_file(self):
        """Основной метод формирования файла-отчета"""
        task_id = self.request.GET.get('id', 0)  # Получаем идентификатор задания
        if task_id:
            row = Task.objects.get(pk=task_id)
            # Данные для заполнения шаблона
            context = {
                'code': row.code,
                'income_number': row.income_number,
                'task_theme': row.task_theme,
                'description': row.description if row.description else "",
                'task_date': row.task_date.strftime('%d.%m.%Y'),
                'user_name': row.task.crtd_sess.user_profile_user_name
            }
            # Имя формируемого файла
            file_name = get_temp_file_path(f"Задание на командировку {prepare_filename(row.code)}.docx")
        else:
            # Формируем пустографку
            context = {'code': "", 'task_theme': '', 'description': "", 'income_number': "", 'task_date': ""}
            file_name = get_temp_file_path("Задание на командировку.docx")
        # Получаем шаблон
        doc = DocxTemplate(get_report_template_path('community', self.template_name))
        # Заполняем шаблон
        doc.render(context)
        # Сохраняем
        doc.save(file_name)
        # Возвращаем результат работы
        return file_name
