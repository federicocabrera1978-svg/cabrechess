# Checklist para publicar CabreChess en itch.io

Para Federico. Los pasos con 🔒 los tenés que hacer vos: son con tu cuenta, tus
datos o tu plata. El resto ya está preparado en esta carpeta.

## 1. Cuenta de itch.io 🔒
- [ ] Entrar a <https://itch.io/register> y crear la cuenta. El **usuario** queda en
      la URL (`https://<usuario>.itch.io/cabrechess`), así que conviene algo como
      `federicocabrera` o `fedecabrera`.
- [ ] Confirmar el email.
- [ ] En *Settings → Profile*: foto, nombre «Federico Cabrera», links a GitHub,
      Ko-fi (`https://ko-fi.com/federicocabrera`) e Instagram si querés.
- [ ] Activar la verificación en dos pasos (*Settings → Two factor auth*).

## 2. Conectar PayPal para cobrar 🔒
- [ ] En *Settings → Payment mode* (o *Payouts*) elegir cómo cobrar:
  - **Direct to you (PayPal)**: el pago va directo a tu PayPal. Es lo más simple
    desde Argentina y no pide entrevista fiscal. Hay que cargar el **email de la
    cuenta PayPal** que usás en Ko-fi.
  - *Collected by itch.io, paid later*: itch.io junta la plata y paga después
    por PayPal o Payoneer; pide completar la **entrevista fiscal** (formulario
    W-8BEN como persona no estadounidense).
- [ ] Revisar el **revenue share** (*Settings → Revenue sharing*): por defecto
      itch.io se queda con el 10 %; se puede cambiar.
- [ ] Verificar en pantalla las condiciones vigentes: itch.io a veces cambia
      qué modos de pago ofrece según el país.

## 3. Crear la página (en borrador) 🔒
- [ ] *Dashboard → Create new project*.
- [ ] Completar los campos con [pagina_en.md](pagina_en.md) (título, URL,
      descripción corta, clasificación «Games», «Downloadable», «Released»,
      género «Strategy», tags, plataformas, links).
- [ ] **Pricing**: «$0 or donate», **suggested donation USD 3**.
- [ ] Pegar la descripción larga en inglés y, si querés, debajo la de
      [pagina_es.md](pagina_es.md) como sección «En español».
- [ ] **Cover image**: subir `cover.png` (630x500).
- [ ] **Screenshots**: subir las de `screenshots/` en orden (01 a 06). Cuando
      esté mergeado el GIF del README, sumar `docs/cabrechess.gif` primero.
- [ ] *Visibility*: dejar en **Draft** y guardar.

## 4. Subir los builds
Opción A, a mano (más simple la primera vez):
- [ ] Descargar los assets de [v1.6.0](https://github.com/federicocabrera1978-svg/cabrechess/releases/tag/v1.6.0)
      (o del release más nuevo) según [assets.md](assets.md).
- [ ] En *Uploads* subir cada archivo y marcar la plataforma (Windows ×2, macOS, Linux).

Opción B, con butler (mejor para las próximas versiones):
- [ ] Instalar butler: <https://itch.io/docs/butler/installing.html>.
- [ ] `butler login` 🔒 (abre el navegador para autorizar tu cuenta).
- [ ] Ensayo (no sube nada, solo descarga, verifica SHA-256 y muestra comandos):
      `./docs/itchio/butler_upload.sh --user <usuario> --tag v1.6.0`
- [ ] Subida real: el mismo comando con `--push`.
- [ ] `butler status <usuario>/cabrechess` para ver que los 4 canales quedaron
      `windows`, `windows-onefile`, `linux` y `mac`.
- [ ] En *Edit game → Uploads*, ponerle a cada upload el nombre de [assets.md](assets.md).

## 5. Revisar y publicar 🔒
- [ ] Abrir la página en borrador (*View page*) y probar la descarga en Windows.
- [ ] Revisar que el botón de pago muestre «$0 or donate» con USD 3 sugerido.
- [ ] Cambiar *Visibility* a **Public** y guardar.
- [ ] Agregar el link de itch.io al README del repo y a Ko-fi (lo puede preparar
      Chess Bot en un PR).

## 6. Próximas versiones
- [ ] Después de cada release en GitHub: `butler_upload.sh --user <usuario> --tag vX.Y.Z --push`.
- [ ] Opcional: un *devlog* en itch.io con las novedades del CHANGELOG.
