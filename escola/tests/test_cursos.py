from typing import cast

from django.urls import reverse
from rest_framework import status
from rest_framework.response import Response
from rest_framework.test import APIClient, APITestCase
from django.contrib.auth.models import User

from escola.models import Curso
from escola.serializers import CursoSerializer


class CursosTestCase(APITestCase):
    client: APIClient

    def setUp(self) -> None:
        self.usuario = User.objects.create_superuser(
            username="admin", password="admin", email="admin@admin.com"
        )
        self.url = reverse("Cursos-list")
        self.client.force_authenticate(user=self.usuario)
        self.curso_01 = Curso.objects.create(
            codigo="T01",
            descricao="descrição do teste 01",
        )
        self.curso_02 = Curso.objects.create(
            codigo="T02",
            descricao="descrição do teste 02",
            nivel="I",
        )

    def test_requisicao_get_para_listar_cursos(self):
        """Teste de requisição GET"""
        response = cast(Response, self.client.get(self.url))

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_requisicao_get_para_listar_um_curso(self):
        """Teste de requisição GET para um curso"""
        response = cast(Response, self.client.get(self.url + '1/'))
        dados_curso = Curso.objects.get(pk=1)
        dados_curso_serializados = CursoSerializer(instance=dados_curso).data

        self.assertEqual(response.data, dados_curso_serializados)

    def test_requisicao_post_para_criar_um_curso(self):
        """Teste de requisição POST para um curso"""
        dados = {
            'codigo': 'T03',
            'descricao': 'descrição do teste 03',
        }
        response = cast(Response, self.client.post(self.url, dados))

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
