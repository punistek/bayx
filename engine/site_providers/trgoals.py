"""TRGoals: sayfa scraper değil; kullanıcı tarafından girilmiş Worker HLS bağlantı listesi."""
from .common import static_list


def discover(client, conf):
    return static_list('trgoals', conf)
