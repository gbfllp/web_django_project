from django.core.management.base import BaseCommand
from tarefas.models import Tarefa

class Command(BaseCommand):
    help = 'Popula a base de dados com dados iniciais do sistema'
    def handle(self, *args, **options):
        self.stdout.write('Iniciando a população da base de dados...\n')

        self.seedTarefas()

        self.stdout.write(self.style.SUCCESS('\nPopulação finalizada!'))

    def seedTarefas(self):
        self.stdout.write('Criando tarefas...\n')

        tarefas_iniciais = [
            'Desligar o despertador',
            'Tomar café da manhã',
            'Levar o cachorro ao banho',
            'Fazer compras',
            'Limpar a casa',
        ]

        contador = 0
        for txtTarefa in tarefas_iniciais:
            tarefa, criada = Tarefa.objects.get_or_create(descricao=txtTarefa)
            if criada:
                contador += 1
                self.stdout.write(self.style.SUCCESS(f'\nTarefa "{txtTarefa}" criada com sucesso!'))

        self.stdout.write(self.style.SUCCESS(f'\n{contador} tarefas criadas com sucesso!'))