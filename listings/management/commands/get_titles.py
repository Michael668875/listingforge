from django.core.management.base import BaseCommand
from django.db import connection


def get_listing_titles():

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT title FROM listings;
        """)

        return cursor.fetchall()


def get_canon_titles():

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT name, slug FROM games;
        """)

        return cursor.fetchall()


def save_titles(listing_titles, canon_titles):

    with open("listing_titles.txt", "w") as f:
        for row in listing_titles:
            f.write(row[0] + "\n")

    with open("canon_titles.txt", "w") as f:
        for row in canon_titles:
            f.write(f"{row[0]}|{row[1]}\n")


class Command(BaseCommand):

    help = "Export listing and canonical game titles"

    def handle(self, *args, **kwargs):

        listing_titles = get_listing_titles()
        canon_titles = get_canon_titles()

        save_titles(listing_titles, canon_titles)

        self.stdout.write("Titles exported successfully.")



