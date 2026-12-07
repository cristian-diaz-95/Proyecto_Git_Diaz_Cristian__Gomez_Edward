# MiBolsillo

Programa de consola en Python para registrar gastos, listarlos y consultar el total gastado.

Repositorio: [Proyecto_Git_Diaz_Cristian__Gomez_Edward](https://github.com/cristian-diaz-95/Proyecto_Git_Diaz_Cristian__Gomez_Edward)

## Integrantes y responsabilidades

- **Cristian Díaz**, GitHub: [cristian-diaz-95](https://github.com/cristian-diaz-95). Creó la estructura inicial, el menú y la rama `feature/registrar-gasto`.
- **Estudiante B**, GitHub: [edalgobar22](https://github.com/edalgobar22). Integró la base, implementó `feature/listar-total`, desarrolló Listar gastos y Ver total, agregó la validación, resolvió el conflicto, realizó el revert y documentó el proyecto.

## Funcionalidades

- Registrar descripción, categoría y valor de un gasto.
- Listar todos los gastos registrados.
- Mostrar la cantidad de gastos y el total gastado.
- Rechazar valores que no sean números, sean cero o sean negativos.
- Mantener los gastos en memoria durante la ejecución del programa.

El archivo `gastos.txt` no se utiliza para guardar datos de prueba. Si se crea localmente, está excluido mediante `.gitignore`.

## Ejecución

Se necesita Python 3.10 o una versión posterior porque el menú utiliza `match/case`.

```bash
python main.py
```

## Flujo de trabajo con Git

Los comandos utilizados fueron:

```bash
git clone URL_DEL_REPOSITORIO
git pull origin main
git switch -c nombre-de-la-rama
git status
git add archivo
git commit -m "tipo: descripcion clara"
git push -u origin nombre-de-la-rama
git switch main
git merge --no-ff nombre-de-la-rama
git push origin main
git log --oneline --graph --decorate --all
```

Cada integrante configuró su identidad antes de crear commits:

```bash
git config --global user.name "Nombre del integrante"
git config --global user.email "correo del integrante"
```

## Repositorio Local y Remoto

El proyecto se inicializó localmente desde cero, se vinculó al repositorio remoto público en GitHub y se publicó en la rama principal `main`:

```bash
git init
git branch -M main
git remote add origin [https://github.com/cristian-diaz-95/Proyecto_Git_Diaz_Cristian__Gomez_Edward.git](https://github.com/cristian-diaz-95/Proyecto_Git_Diaz_Cristian__Gomez_Edward.git)
git push -u origin main
```

## Ramas utilizadas

- `main`: versión integrada y estable.
- `feature/registrar-gasto`: registro de gastos.
- `feature/listar-total`: listado y cálculo del total.
- `fix/validar-valor`: validación de valores positivos.

Las ramas se fusionaron a `main` mediante `git merge --no-ff`. Se conservaron durante la revisión para verificar el flujo y después se eliminaron del remoto conforme a la rúbrica:

```bash
git push origin --delete feature/registrar-gasto
git push origin --delete feature/listar-total
git push origin --delete fix/validar-valor
```

Las ramas ya fueron fusionadas a `main` y se eliminaron del remoto después de verificar las evidencias. Los commits permanecen en el historial del proyecto.

## Capturas de evidencia

Las capturas se tomaron desde Visual Studio Code con Lightshot y muestran únicamente las evidencias solicitadas:

1. **Clonado del repositorio:** ![Clonado](evidence_git/01-clone.png)
2. **Push:** ![Push](evidence_git/02-push.png)
3. **Pull:** ![Pull](evidence_git/03-pull.png)
4. **Merge:** ![Merge](evidence_git/04-merge.png)
5. **Conflicto y resolución:** ![Conflicto](evidence_git/05-conflicto.png)
6. **Revert:** ![Revert](evidence_git/06-revert.png)
7. **Configurar usuario:** ![Configurar usuario](<evidence_git/07-Configurar usuario.jfif>)
8. **Comprobar configuración:** ![Comprobar configuración](<evidence_git/08- Comprobar la configuracion fue ...jfif>)
9. **Crear repositorio local:** ![Crear repositorio local](<evidence_git/09-Crear repositorio local.jfif>)
10. **Crear `.gitignore`:** ![Crear gitignore](<evidence_git/10-Crear gitignore.jfif>)
11. **Configurar repositorio remoto:** ![Configurar repositorio remoto](<evidence_git/11-Configurar repositorio remoto.jfif>)
12. **Crear rama:** ![Crear rama](<evidence_git/12-Crear rama.jfif>)

## Conflicto de merge

El conflicto se generó de forma intencional sobre la misma línea del título del menú:

- `feature/listar-total` propuso `MIBOLSILLO - CONTROL DE GASTOS`.
- `fix/validar-valor` propuso `MIBOLSILLO - MI PRESUPUESTO`.

Primero se fusionó `feature/listar-total` a `main`. Al fusionar después `fix/validar-valor`, Git marcó un conflicto porque ambas ramas habían modificado la misma línea.

Se eligió **Current Change**, conservando `MIBOLSILLO - CONTROL DE GASTOS`, porque describe de forma directa el objetivo del programa y ya era el título integrado en `main`. No se eligió **Incoming Change** porque reemplazaba un título más específico por uno menos relacionado con el menú de gastos. No se eligió **Both Changes** porque dejaría dos títulos distintos en el mismo encabezado.

Evidencia del conflicto y su resolución:

- [Commit de feature/listar-total](https://github.com/cristian-diaz-95/Proyecto_Git_Diaz_Cristian__Gomez_Edward/commit/27f8682)
- [Commit de fix/validar-valor](https://github.com/cristian-diaz-95/Proyecto_Git_Diaz_Cristian__Gomez_Edward/commit/9981eef)
- [Merge de Listar y Total](https://github.com/cristian-diaz-95/Proyecto_Git_Diaz_Cristian__Gomez_Edward/commit/70a2443)
- [Resolución del conflicto](https://github.com/cristian-diaz-95/Proyecto_Git_Diaz_Cristian__Gomez_Edward/commit/bddbd1b)

## Revertir un cambio

Se simuló un error cambiando el total para que restara los gastos:

1. [Commit con el error](https://github.com/cristian-diaz-95/Proyecto_Git_Diaz_Cristian__Gomez_Edward/commit/c719d4b)
2. [Commit creado con git revert](https://github.com/cristian-diaz-95/Proyecto_Git_Diaz_Cristian__Gomez_Edward/commit/c1359fc)

El commit revertido permanece visible en el historial y el código volvió a sumar correctamente los valores.

## Commits principales

- [Registro de gastos](https://github.com/cristian-diaz-95/Proyecto_Git_Diaz_Cristian__Gomez_Edward/commit/e0d93ac)
- [Listado de gastos](https://github.com/cristian-diaz-95/Proyecto_Git_Diaz_Cristian__Gomez_Edward/commit/76bca39)
- [Cálculo del total](https://github.com/cristian-diaz-95/Proyecto_Git_Diaz_Cristian__Gomez_Edward/commit/318f118)
- [Validación de valores](https://github.com/cristian-diaz-95/Proyecto_Git_Diaz_Cristian__Gomez_Edward/commit/9981eef)
- [Historial completo](https://github.com/cristian-diaz-95/Proyecto_Git_Diaz_Cristian__Gomez_Edward/commits/main)

## .gitignore

El repositorio excluye:

- `__pycache__/` y archivos compilados de Python.
- Entornos virtuales.
- `.env` y archivos con información sensible.
- Archivos temporales y logs.
- `gastos.txt`, si se usa para pruebas locales.
