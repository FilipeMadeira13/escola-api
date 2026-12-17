# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

Django 6.1 + Django REST Framework API for managing students (`Estudante`), courses (`Curso`) and enrollments (`Matricula`). Single app `escola/`; project config lives in `setup/`. Python 3.13 (see `.python-version`), virtualenv in `.venv/`, SQLite database.

Code, identifiers, docstrings, test names and commit messages are in Portuguese. Commits follow Conventional Commits with a Portuguese description, e.g. `feat(estudantes): validar CPF com validate-docbr`, `test(auth): ...`.

## Commands

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt

python manage.py migrate
python manage.py runserver          # API at /, admin at /admin/, docs at /swagger/ and /redoc/
python manage.py check

python manage.py test                                                   # all tests
python manage.py test escola.tests.test_models                          # one module
python manage.py test escola.tests.test_cursos.CursosTestCase           # one class
python manage.py test escola.tests.test_cursos.CursosTestCase.test_xxx  # one test

python popular_banco_estudantes.py   # seed 50 fake students (Faker pt_BR)
python popular_banco_cursos.py       # seed courses
```

`setup/settings.py` reads `DJANGO_SECRET_KEY` from `.env` via `os.environ[...]` — Django (including tests) fails to start without it. There is no linter/formatter configured.

## Architecture

- **Routing** (`setup/urls.py`): a DRF `DefaultRouter` registers the three ModelViewSets with basenames `Estudantes`, `Cursos`, `Matriculas` — use these for `reverse()` (e.g. `reverse('Estudantes-list')`, `reverse('Cursos-detail', args=[pk])`). The nested lists `/estudantes/<pk>/matriculas/` and `/cursos/<pk>/matriculas/` are separate `ListAPIView`s with no URL name.
- **Auth/permissions** (global, in `REST_FRAMEWORK` settings): HTTP Basic auth only. Default permission is `escola.permissions.PermissoesModeloComLeitura`, which extends `DjangoModelPermissions` so that **GET also requires `view_<model>` permission** — plain authenticated users without model perms get 403. Exception: `CursoViewSet` overrides with `IsAuthenticatedOrReadOnly` (public reads).
- **Throttling**: global `anon` 20/day and `user` 50/day; `MatriculaViewSet` uses `MatriculaAnonRateThrottle` (5/day for anon). `MatriculaViewSet` only allows `get`/`post` (`http_method_names`).
- **Versioning**: `QueryParameterVersioning` — `?version=v2` on `/estudantes/` switches to `EstudanteSerializerV2` (omits `cpf` and `data_nascimento`). Other endpoints are unversioned.
- **Pagination**: `PageNumberPagination`, page size 20 — list responses are wrapped in `{count, next, previous, results}`.
- **Validation**: field-level business rules live in `escola/validators.py` (CPF via `validate_docbr`, name must be `isalpha()` — so no spaces, phone must match `NN NNNNN-NNNN`) and are applied in `EstudanteSerializer.validate()`, not on the model. `EstudanteSerializerV2` does not run these validators.
- **Swagger**: `drf_yasg` generates `/swagger/` and `/redoc/`. The nested list views check `swagger_fake_view` in `get_queryset` to avoid touching `self.kwargs` during schema generation — keep that guard when adding similar views.
- Deleting an `Estudante` or `Curso` cascades to its `Matricula`s.

## Tests

Tests live in the `escola/tests/` package (one module per area: models, serializers, authentication, and per-resource endpoint tests). Endpoint tests use `APITestCase`, create a superuser in `setUp`, and call `self.client.force_authenticate(...)`; they annotate `client: APIClient` and wrap responses with `cast(Response, ...)` for type checking.

Note: the README is partly outdated (it says there are no tests, and its student POST example uses a phone format that the validator rejects).
