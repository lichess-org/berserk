from unittest.mock import Mock

import pytest
import requests

from berserk.clients.games import Games


@pytest.mark.parametrize("division", [True, False, None])
@pytest.mark.parametrize(
    "method, arg, streamed",
    [
        ("export", "abcd1234", False),
        ("export_ongoing_by_player", "alice", True),
        ("export_by_player", "alice", True),
        ("export_multi", "abcd1234", True),
    ],
)
def test_export_division(method, arg, streamed, division):
    session = Mock(spec=requests.Session)
    response = session.request.return_value
    response.json.return_value = {}
    response.iter_lines.return_value = []
    options = {} if division is None else {"division": division}
    result = getattr(Games(session), method)(arg, accuracy=True, **options)
    if streamed:
        list(result)

    params = session.request.call_args.kwargs["params"]
    assert params.get("division") is division
    assert params["accuracy"] is True
