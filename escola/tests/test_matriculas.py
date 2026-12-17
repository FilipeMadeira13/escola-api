from typing import cast

from django.urls import reverse
from rest_framework import status
from rest_framework.response import Response
from rest_framework.test import APIClient, APITestCase
from django.contrib.auth.models import User

from escola.models import Curso, Estudante, Matricula
from escola.serializers import MatriculaSerializer


class MatriculasTestCase(APITestCase):
    client: APIClient

    def setUp(self) -> None:
        self.usuario = User.objects.create_superuser(
            username="admin", password="admin", email="admin@admin.com"
        )
        self.url = reverse("Matriculas-list")
        self.client.force_authenticate(user=self.usuario)
        self.estudante_01 = Estudante.objects.create(
            nome="Estudante Teste UM",
            email="estudanteteste01@gmail.com",
            cpf="86178844018",
            data_nascimento="2021-02-01",
            numero_celular="85 99999-9999",
        )
        self.estudante_02 = Estudante.objects.create(
            nome="Estudante Teste DOIS",
            email="estudanteteste02@gmail.com",
            cpf="74474075005",
            data_nascimento="2021-02-01",
            numero_celular="85 99999-9999",
        )
        self.curso_01 = Curso.objects.create(
            codigo="T01",
            descricao="descrição do teste 01",
        )
        self.matricula_01 = Matricula.objects.create(
            estudante=self.estudante_01,
            curso=self.curso_01,
        )
        self.matricula_02 = Matricula.objects.create(
            estudante=self.estudante_02,
            curso=self.curso_01,
            periodo="V",
        )

    def test_requisicao_get_para_listar_matriculas(self):
        """Teste de requisição GET"""
        response = cast(Response, self.client.get(self.url))

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_requisicao_get_para_listar_uma_matricula(self):
            """Teste de requisição GET para uma matricula"""
            response = cast(Response, self.client.get(self.url + '1/'))
            dados_matricula = Matricula.objects.get(pk=1)
            dados_matricula_serializados = MatriculaSerializer(instance=dados_matricula).data
    
            self.assertEqual(response.data, dados_matricula_serializados)
    
    def test_requisicao_post_para_criar_uma_matricula(self):
        """Teste de requisição POST para uma matricula"""
        dados = {
            'estudante': self.estudante_01.pk,
            'curso': self.curso_01.pk,
        }
        response = cast(Response, self.client.post(self.url, dados))

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)