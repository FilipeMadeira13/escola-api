from django.test import TestCase

from escola.models import Curso, Estudante, Matricula
from escola.serializers import CursoSerializer, EstudanteSerializer, MatriculaSerializer


class SerializerEstudanteTestCase(TestCase):
    def setUp(self) -> None:
        self.estudante = Estudante(
            nome="Teste",
            email="teste@teste.com",
            cpf="58184923031",
            data_nascimento="2023-12-12",
            numero_celular="85 99999-9999",
        )
        self.estudante_serializer = EstudanteSerializer(instance=self.estudante)

    def test_verifica_campos_serializados_de_estudante(self):
        """Teste que verifica os campos que estão sendo serializados de estudante"""
        dados = self.estudante_serializer.data

        self.assertEqual(
            set(dados),
            set(["id", "nome", "email", "cpf", "data_nascimento", "numero_celular"]),
        )

    def test_verifica_conteudo_dos_campos_serializados_de_estudante(self):
        """Teste que verifica o conteúdo dos campos que estão sendo serializados de estudante"""
        dados = dict(self.estudante_serializer.data)

        self.assertEqual(dados["nome"], self.estudante.nome)
        self.assertEqual(dados["email"], self.estudante.email)
        self.assertEqual(dados["cpf"], self.estudante.cpf)
        self.assertEqual(dados["data_nascimento"], self.estudante.data_nascimento)
        self.assertEqual(dados["numero_celular"], self.estudante.numero_celular)


class SerializerCursoTestCase(TestCase):
    def setUp(self) -> None:
        self.curso = Curso.objects.create(
            codigo="T01",
            descricao="teste",
        )
        self.curso_serializer = CursoSerializer(instance=self.curso)

    def test_verifica_campos_serializados_de_curso(self):
        """Teste que verifica os campos que estão sendo serializados de curso"""
        dados = self.curso_serializer.data

        self.assertEqual(set(dados), set(["id", "codigo", "descricao", "nivel"]))

    def test_verifica_conteudo_dos_campos_serializados_de_curso(self):
        """Teste que verifica o conteúdo dos campos que estão sendo serializados de curso"""
        dados = dict(self.curso_serializer.data)

        self.assertEqual(dados['codigo'], self.curso.codigo)
        self.assertEqual(dados['descricao'], self.curso.descricao)
        self.assertEqual(dados['nivel'], self.curso.nivel)


class SerializerMatriculaTestCase(TestCase):
    def setUp(self) -> None:
        self.estudante = Estudante(
            nome="Teste",
            email="teste@teste.com",
            cpf="58184923031",
            data_nascimento="2023-12-12",
            numero_celular="85 99999-9999",
        )
        self.curso = Curso(
            codigo='T01',
            descricao='teste',
        )
        self.matricula = Matricula(
            estudante=self.estudante,
            curso=self.curso,
        )
        self.matricula_serializer = MatriculaSerializer(instance=self.matricula)

    def test_verifica_campos_serializados_de_matricula(self):
        """Teste que verifica os campos que estão sendo serializados de matricula"""
        dados = self.matricula_serializer.data

        self.assertEqual(set(dados), set(['id', 'estudante', 'curso', 'periodo']))

    def test_verifica_conteudo_dos_campos_serializados_de_matricula(self):
        """Teste que verifica o conteúdo dos campos que estão sendo serializados de matricula"""
        dados = dict(self.matricula_serializer.data)

        self.assertEqual(dados['estudante'], self.matricula.estudante.pk)
        self.assertEqual(dados['curso'], self.matricula.curso.pk)
        self.assertEqual(dados['periodo'], self.matricula.periodo)