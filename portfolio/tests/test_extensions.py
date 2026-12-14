def test_recherche_trouve_un_article(client):
    html = client.get("/blog?q=Article 7").get_data(as_text=True)
    assert "Article 7" in html
    assert "Article 6" not in html


def test_recherche_sans_resultat(client):
    html = client.get("/blog?q=zzzzintrouvable").get_data(as_text=True)
    assert "Article 7" not in html
    assert "Article 1" not in html


def test_recherche_ignore_les_brouillons(client):
    html = client.get("/blog?q=Brouillon").get_data(as_text=True)
    assert "Brouillon secret" not in html