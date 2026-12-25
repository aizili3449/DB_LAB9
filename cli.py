import click
from db import get_conn

@click.group()
def cli():
    pass

@cli.command()
@click.argument("titre")
@click.option("--credits", default=3, help="Nombre de credits du cours")
def add_course(titre, credits):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO COURS (titre, credits) VALUES (%s, %s)", (titre, credits))
    conn.commit()
    click.echo(f"Cours '{titre}' ajoute.")
    cur.close()
    conn.close()

@cli.command()
def list_courses():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, titre, credits FROM COURS")
    rows = cur.fetchall()
    for row in rows:
        click.echo(f"{row[0]} | {row[1]} | {row[2]} credits")
    cur.close()
    conn.close()

@cli.command()
@click.argument("course_id", type=int)
@click.argument("nouveau_titre")
def update_course(course_id, nouveau_titre):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("UPDATE COURS SET titre = %s WHERE id = %s", (nouveau_titre, course_id))
    conn.commit()
    click.echo(f"Cours {course_id} mis a jour en '{nouveau_titre}'.")
    cur.close()
    conn.close()

@cli.command()
@click.argument("course_id", type=int)
def delete_course(course_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM COURS WHERE id = %s", (course_id,))
    conn.commit()
    click.echo(f"Cours {course_id} supprime.")
    cur.close()
    conn.close()

if __name__ == "__main__":
    cli()
