import os
import re
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'listingforge.settings')
django.setup()
from listings.models import Listing
from canon.models import Platform, TitleCleanupTerm, Game

from listings.services.clean_titles import get_titles, load_platforms


def clean_slug(slug):

    return slug.replace("-", " ").lower()


def load_canon_games():

    games = Game.objects.values_list(
        "slug",
        "igdb_id",
        "platforms__name"
    )

    canon_games = {}

    for slug, igdb_id, platform in games:

        if platform not in canon_games:
            canon_games[platform] = {}

        cleaned_slug = clean_slug(slug)
        
        # create dictionary of platform, slug, igdb_id
        canon_games[platform][cleaned_slug] = igdb_id

    return canon_games

def find_title_platform():
    platforms, abbs = load_platforms()

    titles = get_titles()

    words = sorted(
        (platform for platform in platforms + abbs if platform),
        key=len,
        reverse=True
    )

    matches = []

    for id, title in titles:
        
    
    # if title contains a word from words return listing id and platform
    return matches


def find_canon_title():
    listing_ids, platforms = find_title_platform()

    slug, igdb_id, platform_name = load_canon_games()

    # for platform in platforms find matching igdb_id, 
    # then compare slug to clean_title from listing_ids
    # i.e. for ps2 find titles that contain ps2 etc.



def find_title_platform():

    platforms, abbs = load_platforms()

    titles = get_titles()

    words = []

    for platform, abb in zip(platforms, abbs):

        words.append((platform, platform))

        if abb:
            words.append((abb, platform))

    words.sort(key=lambda x: len(x[0]), reverse=True)

    matches = []

    for id, title in titles:

        for word, platform in words:

            pattern = rf'\b{re.escape(word)}\b'

            if re.search(pattern, title, re.IGNORECASE):

                matches.append({
                    "id": id,
                    "title": title,
                    "platform": platform
                })

                break

    return matches






def find_canon_title():

    listings = find_title_platform()

    canon_games = load_canon_games()

    matches = []

    for listing in listings:

        platform = listing["platform"]
        title = listing["clean_title"]

        platform_games = canon_games.get(platform, {})

        igdb_id = platform_games.get(title)

        if igdb_id:

            matches.append({
                "listing_id": listing["id"],
                "igdb_id": igdb_id
            })

    return matches


# Here I'm assuming you'll add clean_title to the dictionaries returned by
# find_title_platform(), using your existing cleaning function.


