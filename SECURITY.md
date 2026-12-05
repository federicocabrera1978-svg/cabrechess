# Política de seguridad

*[English below](#security-policy-english)*

## Versiones con soporte

CabreChess es un proyecto de una sola persona; las correcciones de seguridad
salen en la última versión publicada.

| Versión | Soporte de seguridad |
| ------- | -------------------- |
| 1.6.x (última) | ✅ Sí |
| < 1.6   | ❌ No: actualizá a la última desde [Releases](https://github.com/federicocabrera1978-svg/cabrechess/releases) |

Cuando salga una versión nueva, la anterior deja de recibir parches.

## Cómo reportar una vulnerabilidad

**No abras un issue público** con los detalles. Usá el reporte privado de
vulnerabilidades de GitHub:

1. Entrá a la pestaña **Security** del repositorio.
2. Hacé clic en **Report a vulnerability**
   (enlace directo: <https://github.com/federicocabrera1978-svg/cabrechess/security/advisories/new>).
3. Contá qué versión y sistema usás, cómo reproducirlo y qué impacto tiene
   (por ejemplo, un `.pgn` o un FEN que cuelga la app, o algo en el pipeline
   de release).

El reporte queda visible solo para vos y para el mantenedor.

## Tiempos de respuesta

Son objetivos de buena fe, no un SLA:

| Etapa | Plazo |
| ----- | ----- |
| Acuse de recibo | hasta **7 días** |
| Evaluación inicial (si es una vulnerabilidad y su gravedad) | hasta **14 días** |
| Corrección publicada para gravedad alta o crítica | hasta **30 días** |
| Corrección para gravedad media o baja | en la próxima versión, hasta **90 días** |

Te voy a mantener al tanto en el mismo reporte. Cuando haya una corrección se
publica un *security advisory* con crédito para quien lo reportó (si querés).

## Alcance

Entra: el código de este repositorio, los ejecutables de
[Releases](https://github.com/federicocabrera1978-svg/cabrechess/releases) y los
workflows de GitHub Actions que los generan.

No entra: Stockfish u otros motores externos que configures vos, ni problemas
de tu sistema operativo o antivirus (los falsos positivos se explican en el
README).

## Verificar lo que descargás

Cada asset del release trae su `.sha256` y, desde la versión que incluye la
atestación de build, se puede verificar su procedencia con
`gh attestation verify <archivo> -R federicocabrera1978-svg/cabrechess`.
La política de firma de código está en [CODE_SIGNING_POLICY.md](CODE_SIGNING_POLICY.md).

---

# Security policy (English)

## Supported versions

| Version | Security fixes |
| ------- | -------------- |
| 1.6.x (latest) | ✅ Yes |
| < 1.6   | ❌ No, please upgrade from [Releases](https://github.com/federicocabrera1978-svg/cabrechess/releases) |

Only the latest release gets security fixes.

## Reporting a vulnerability

**Please do not open a public issue.** Use GitHub private vulnerability
reporting: go to the **Security** tab and click **Report a vulnerability**
(<https://github.com/federicocabrera1978-svg/cabrechess/security/advisories/new>).
Include the version and OS, steps to reproduce and the impact.

## Response times

Best-effort targets, not an SLA: acknowledgement within **7 days**, initial
assessment within **14 days**, a fix for high/critical issues within **30 days**
and for medium/low issues in the next release (within **90 days**). Fixed issues
get a security advisory crediting the reporter if they wish.

## Scope

In scope: this repository's code, the binaries on Releases and the GitHub
Actions workflows that build them. Out of scope: third-party engines such as
Stockfish that you configure yourself, and antivirus false positives.
