# Data Model: Cuentas y acceso

## User (`accounts.User`, extiende `AbstractUser`)

| Campo | Tipo | Reglas |
| --- | --- | --- |
| email | EmailField | único, en minúsculas; es el identificador (`USERNAME_FIELD`) |
| name | CharField(150) | obligatorio |
| phone | CharField(20) | opcional |
| is_active, is_staff, is_superuser, date_joined, last_login | heredados | |

Sin `username`, `first_name` ni `last_name`. La verificación del correo vive en `allauth.account.EmailAddress`.

## TermsVersion

| Campo | Tipo | Reglas |
| --- | --- | --- |
| version | CharField(20) | único |
| terms_url, privacy_url | URLField | |
| effective_at | DateTimeField | la vigente es la última con fecha pasada |

## TermsAcceptance

| Campo | Tipo | Reglas |
| --- | --- | --- |
| user | FK User | |
| terms_version | FK TermsVersion (PROTECT) | |
| accepted_at | DateTimeField | automático |

Restricción: único por (`user`, `terms_version`).
