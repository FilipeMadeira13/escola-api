from django.test import TestCase

from escola.models import Curso, Estudante, Matricula


class ModelEstudanteTestCase(TestCase):
    # def teste_falha(self):
    #     self.fail('Teste falhou :(')

    def setUp(self) -> None:
        self.estudante = Estudante.objects.create(
            nome="Teste",
            email="teste@teste.com",
            cpf="58184923031",
            data_nascimento="2023-12-12",
            numero_celular="85 99999-9999",
        )

    def test_verifica_atributos_de_estudante(self):
        """Teste que verifica os atributos do modelo de Estudante"""
        self.assertEqual(self.estudante.nome, "Teste")
        self.assertEqual(self.estudante.email, "teste@teste.com")
        self.assertEqual(self.estudante.cpf, "58184923031")
        self.assertEqual(self.estudante.data_nascimento, "2023-12-12")
        self.assertEqual(self.estudante.numero_celular, "85 99999-9999")


class ModelCursoTestCase(TestCase):
    def setUp(self) -> None:
        self.curso = Curso.objects.create(
            codigo='T01',
            descricao='teste',
        )

    def test_verifica_atributos_de_curso(self):
        """Teste que verifica os atributos do modelo de Curso"""
        self.assertEqual(self.curso.codigo, 'T01')
        self.assertEqual(self.curso.descricao, 'teste')
        self.assertEqual(self.curso.nivel, 'B')


class ModelMatriculaTestCase(TestCase):
    def setUp(self) -> None:
        self.estudante = Estudante.objects.create(
            nome="Teste",
            email="teste@teste.com",
            cpf="58184923031",
            data_nascimento="2023-12-12",
            numero_celular="85 99999-9999",
        )
        self.curso = Curso.objects.create(
            codigo='T01',
            descricao='teste',
        )
        self.matricula = Matricula.objects.create(
            estudante=self.estudante,
            curso=self.curso,
        )

    def test_verifica_atributos_de_matricula(self):
        """Teste que verifica os atributos do modelo de Curso"""
        self.assertEqual(self.matricula.estudante.nome, 'Teste')
        self.assertEqual(self.matricula.curso.codigo, 'T01')
        self.assertEqual(self.matricula.periodo, 'M')