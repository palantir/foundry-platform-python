#  Copyright 2024 Palantir Technologies, Inc.
#
#  Licensed under the Apache License, Version 2.0 (the "License");
#  you may not use this file except in compliance with the License.
#  You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing, software
#  distributed under the License is distributed on an "AS IS" BASIS,
#  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#  See the License for the specific language governing permissions and
#  limitations under the License.


from dataclasses import dataclass
from typing import Any
from typing import Literal


@dataclass
class Config:
    """
    Configuration for the HTTP session.
    """

    default_headers: dict[str, str] | None = None
    """HTTP headers to include with all requests."""

    proxies: dict[Literal["http", "https"], str] | None = None
    """Proxies to use for HTTP and HTTPS requests."""

    timeout: int | float | None = None
    """The default timeout for all requests in seconds."""

    verify: bool | str = True
    """
    SSL verification, can be a boolean or a path to a CA bundle. When using an HTTPS proxy,
    connection this value will be passed to the proxy's SSL context as well.
    """

    default_params: dict[str, Any] | None = None
    """URL query parameters to include with all requests."""

    scheme: Literal["http", "https"] = "https"
    """URL scheme to use ('http' or 'https'). Defaults to 'https'."""

    max_retries: int | None = None
    """
    The maximum number of times a failed request is retried.
    If no value is provided, it defaults to 4.
    """

    propagate_qos: Literal["AUTOMATIC_RETRY", "PROPAGATE_429_AND_503_TO_CALLER"] | None = None
    """Indicates whether 429 and 503 status codes should be propagated as exceptions or retried."""

    backoff_slot_size_ms: int | None = None
    """
    The size of one backoff time slot in milliseconds for call retries. For example,
    an exponential backoff retry algorithm may choose a backoff time in [0, backoffSlotSize * 2^c]
    for the c-th retry.
    If no value is provided, it defaults to 250 milliseconds.
    """
