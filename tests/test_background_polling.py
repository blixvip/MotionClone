import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = (ROOT / 'web' / 'app.js').read_text(encoding='utf-8')
LIBRARY = (ROOT / 'web' / 'library.js').read_text(encoding='utf-8')


def test_polling_timers_send_nothing_while_the_tab_is_hidden():
    assert 'setInterval(()=>{if(!document.hidden)poll();},1800)' in APP
    assert 'setInterval(()=>{if(!document.hidden)status();},30000)' in APP
    timer = [line for line in LIBRARY.splitlines() if 'setInterval' in line]
    assert len(timer) == 1 and timer[0].startswith('setInterval(()=>{if(document.hidden)return;'), timer


def test_returning_to_the_tab_refreshes_status_job_and_library():
    assert re.search(r"document\.addEventListener\('visibilitychange',\(\)=>\{if\(document\.hidden\)return;"
                     r"status\(\);poll\(\);refreshLibrary\(\);\}\)", APP), 'no visibilitychange catch-up in app.js'
