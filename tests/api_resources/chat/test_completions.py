# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from sambanova import SambaNova, AsyncSambaNova
from tests.utils import assert_matches_type
from sambanova.types.chat import CompletionCreateResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestCompletions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create_overload_1(self, client: SambaNova) -> None:
        completion = client.chat.completions.create(
            messages=[
                {
                    "content": "create a poem using palindromes",
                    "role": "user",
                }
            ],
            model="gpt-oss-120b",
        )
        assert_matches_type(CompletionCreateResponse, completion, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_1(self, client: SambaNova) -> None:
        completion = client.chat.completions.create(
            messages=[
                {
                    "content": "create a poem using palindromes",
                    "role": "user",
                }
            ],
            model="gpt-oss-120b",
            audio={},
            chat_template_kwargs={"enable_thinking": True},
            enable_queue_metrics=True,
            frequency_penalty=-2,
            function_call="string",
            functions=[{}],
            ignore_eos=True,
            logit_bias={},
            logprobs=True,
            max_completion_tokens=2048,
            max_tokens=2048,
            metadata={},
            min_p=0,
            min_tokens=0,
            modalities=["string"],
            moderation="string",
            n=1,
            parallel_tool_calls=True,
            prediction={},
            presence_penalty=-2,
            prompt_cache_key="prompt_cache_key",
            prompt_cache_options={},
            prompt_cache_retention="prompt_cache_retention",
            reasoning_effort="low",
            repetition_penalty=1,
            response_format={
                "json_schema": {
                    "name": "User",
                    "description": "JSON schema for a simple user object",
                    "schema": {
                        "type": "object",
                        "properties": {
                            "id": {
                                "type": "string",
                                "description": "Unique identifier for the user",
                            },
                            "name": {
                                "type": "string",
                                "description": "Full name of the user",
                            },
                        },
                        "required": ["id", "name"],
                    },
                    "strict": False,
                },
                "type": "json_schema",
            },
            safety_identifier="safety_identifier",
            seed=0,
            service_tier="service_tier",
            stop="\n",
            stop_sequences="string",
            store=True,
            stream=False,
            stream_options={"include_usage": True},
            temperature=0.7,
            tool_choice="none",
            tools=[
                {
                    "function": {
                        "name": "name",
                        "description": "description",
                        "parameters": {"foo": "bar"},
                    },
                    "type": "type",
                }
            ],
            top_k=5,
            top_logprobs=0,
            top_p=1,
            user="user",
            verbosity="verbosity",
            web_search_options={},
        )
        assert_matches_type(CompletionCreateResponse, completion, path=["response"])

    @parametrize
    def test_raw_response_create_overload_1(self, client: SambaNova) -> None:
        response = client.chat.completions.with_raw_response.create(
            messages=[
                {
                    "content": "create a poem using palindromes",
                    "role": "user",
                }
            ],
            model="gpt-oss-120b",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        completion = response.parse()
        assert_matches_type(CompletionCreateResponse, completion, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_1(self, client: SambaNova) -> None:
        with client.chat.completions.with_streaming_response.create(
            messages=[
                {
                    "content": "create a poem using palindromes",
                    "role": "user",
                }
            ],
            model="gpt-oss-120b",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            completion = response.parse()
            assert_matches_type(CompletionCreateResponse, completion, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_2(self, client: SambaNova) -> None:
        completion_stream = client.chat.completions.create(
            messages=[
                {
                    "content": "create a poem using palindromes",
                    "role": "user",
                }
            ],
            model="gpt-oss-120b",
            stream=True,
        )
        completion_stream.response.close()

    @parametrize
    def test_method_create_with_all_params_overload_2(self, client: SambaNova) -> None:
        completion_stream = client.chat.completions.create(
            messages=[
                {
                    "content": "create a poem using palindromes",
                    "role": "user",
                }
            ],
            model="gpt-oss-120b",
            stream=True,
            audio={},
            chat_template_kwargs={"enable_thinking": True},
            enable_queue_metrics=True,
            frequency_penalty=-2,
            function_call="string",
            functions=[{}],
            ignore_eos=True,
            logit_bias={},
            logprobs=True,
            max_completion_tokens=2048,
            max_tokens=2048,
            metadata={},
            min_p=0,
            min_tokens=0,
            modalities=["string"],
            moderation="string",
            n=1,
            parallel_tool_calls=True,
            prediction={},
            presence_penalty=-2,
            prompt_cache_key="prompt_cache_key",
            prompt_cache_options={},
            prompt_cache_retention="prompt_cache_retention",
            reasoning_effort="low",
            repetition_penalty=1,
            response_format={
                "json_schema": {
                    "name": "User",
                    "description": "JSON schema for a simple user object",
                    "schema": {
                        "type": "object",
                        "properties": {
                            "id": {
                                "type": "string",
                                "description": "Unique identifier for the user",
                            },
                            "name": {
                                "type": "string",
                                "description": "Full name of the user",
                            },
                        },
                        "required": ["id", "name"],
                    },
                    "strict": False,
                },
                "type": "json_schema",
            },
            safety_identifier="safety_identifier",
            seed=0,
            service_tier="service_tier",
            stop="\n",
            stop_sequences="string",
            store=True,
            stream_options={"include_usage": True},
            temperature=0.7,
            tool_choice="none",
            tools=[
                {
                    "function": {
                        "name": "name",
                        "description": "description",
                        "parameters": {"foo": "bar"},
                    },
                    "type": "type",
                }
            ],
            top_k=5,
            top_logprobs=0,
            top_p=1,
            user="user",
            verbosity="verbosity",
            web_search_options={},
        )
        completion_stream.response.close()

    @parametrize
    def test_raw_response_create_overload_2(self, client: SambaNova) -> None:
        response = client.chat.completions.with_raw_response.create(
            messages=[
                {
                    "content": "create a poem using palindromes",
                    "role": "user",
                }
            ],
            model="gpt-oss-120b",
            stream=True,
        )

        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stream = response.parse()
        stream.close()

    @parametrize
    def test_streaming_response_create_overload_2(self, client: SambaNova) -> None:
        with client.chat.completions.with_streaming_response.create(
            messages=[
                {
                    "content": "create a poem using palindromes",
                    "role": "user",
                }
            ],
            model="gpt-oss-120b",
            stream=True,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stream = response.parse()
            stream.close()

        assert cast(Any, response.is_closed) is True


class TestAsyncCompletions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create_overload_1(self, async_client: AsyncSambaNova) -> None:
        completion = await async_client.chat.completions.create(
            messages=[
                {
                    "content": "create a poem using palindromes",
                    "role": "user",
                }
            ],
            model="gpt-oss-120b",
        )
        assert_matches_type(CompletionCreateResponse, completion, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_1(self, async_client: AsyncSambaNova) -> None:
        completion = await async_client.chat.completions.create(
            messages=[
                {
                    "content": "create a poem using palindromes",
                    "role": "user",
                }
            ],
            model="gpt-oss-120b",
            audio={},
            chat_template_kwargs={"enable_thinking": True},
            enable_queue_metrics=True,
            frequency_penalty=-2,
            function_call="string",
            functions=[{}],
            ignore_eos=True,
            logit_bias={},
            logprobs=True,
            max_completion_tokens=2048,
            max_tokens=2048,
            metadata={},
            min_p=0,
            min_tokens=0,
            modalities=["string"],
            moderation="string",
            n=1,
            parallel_tool_calls=True,
            prediction={},
            presence_penalty=-2,
            prompt_cache_key="prompt_cache_key",
            prompt_cache_options={},
            prompt_cache_retention="prompt_cache_retention",
            reasoning_effort="low",
            repetition_penalty=1,
            response_format={
                "json_schema": {
                    "name": "User",
                    "description": "JSON schema for a simple user object",
                    "schema": {
                        "type": "object",
                        "properties": {
                            "id": {
                                "type": "string",
                                "description": "Unique identifier for the user",
                            },
                            "name": {
                                "type": "string",
                                "description": "Full name of the user",
                            },
                        },
                        "required": ["id", "name"],
                    },
                    "strict": False,
                },
                "type": "json_schema",
            },
            safety_identifier="safety_identifier",
            seed=0,
            service_tier="service_tier",
            stop="\n",
            stop_sequences="string",
            store=True,
            stream=False,
            stream_options={"include_usage": True},
            temperature=0.7,
            tool_choice="none",
            tools=[
                {
                    "function": {
                        "name": "name",
                        "description": "description",
                        "parameters": {"foo": "bar"},
                    },
                    "type": "type",
                }
            ],
            top_k=5,
            top_logprobs=0,
            top_p=1,
            user="user",
            verbosity="verbosity",
            web_search_options={},
        )
        assert_matches_type(CompletionCreateResponse, completion, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_1(self, async_client: AsyncSambaNova) -> None:
        response = await async_client.chat.completions.with_raw_response.create(
            messages=[
                {
                    "content": "create a poem using palindromes",
                    "role": "user",
                }
            ],
            model="gpt-oss-120b",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        completion = await response.parse()
        assert_matches_type(CompletionCreateResponse, completion, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_1(self, async_client: AsyncSambaNova) -> None:
        async with async_client.chat.completions.with_streaming_response.create(
            messages=[
                {
                    "content": "create a poem using palindromes",
                    "role": "user",
                }
            ],
            model="gpt-oss-120b",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            completion = await response.parse()
            assert_matches_type(CompletionCreateResponse, completion, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_2(self, async_client: AsyncSambaNova) -> None:
        completion_stream = await async_client.chat.completions.create(
            messages=[
                {
                    "content": "create a poem using palindromes",
                    "role": "user",
                }
            ],
            model="gpt-oss-120b",
            stream=True,
        )
        await completion_stream.response.aclose()

    @parametrize
    async def test_method_create_with_all_params_overload_2(self, async_client: AsyncSambaNova) -> None:
        completion_stream = await async_client.chat.completions.create(
            messages=[
                {
                    "content": "create a poem using palindromes",
                    "role": "user",
                }
            ],
            model="gpt-oss-120b",
            stream=True,
            audio={},
            chat_template_kwargs={"enable_thinking": True},
            enable_queue_metrics=True,
            frequency_penalty=-2,
            function_call="string",
            functions=[{}],
            ignore_eos=True,
            logit_bias={},
            logprobs=True,
            max_completion_tokens=2048,
            max_tokens=2048,
            metadata={},
            min_p=0,
            min_tokens=0,
            modalities=["string"],
            moderation="string",
            n=1,
            parallel_tool_calls=True,
            prediction={},
            presence_penalty=-2,
            prompt_cache_key="prompt_cache_key",
            prompt_cache_options={},
            prompt_cache_retention="prompt_cache_retention",
            reasoning_effort="low",
            repetition_penalty=1,
            response_format={
                "json_schema": {
                    "name": "User",
                    "description": "JSON schema for a simple user object",
                    "schema": {
                        "type": "object",
                        "properties": {
                            "id": {
                                "type": "string",
                                "description": "Unique identifier for the user",
                            },
                            "name": {
                                "type": "string",
                                "description": "Full name of the user",
                            },
                        },
                        "required": ["id", "name"],
                    },
                    "strict": False,
                },
                "type": "json_schema",
            },
            safety_identifier="safety_identifier",
            seed=0,
            service_tier="service_tier",
            stop="\n",
            stop_sequences="string",
            store=True,
            stream_options={"include_usage": True},
            temperature=0.7,
            tool_choice="none",
            tools=[
                {
                    "function": {
                        "name": "name",
                        "description": "description",
                        "parameters": {"foo": "bar"},
                    },
                    "type": "type",
                }
            ],
            top_k=5,
            top_logprobs=0,
            top_p=1,
            user="user",
            verbosity="verbosity",
            web_search_options={},
        )
        await completion_stream.response.aclose()

    @parametrize
    async def test_raw_response_create_overload_2(self, async_client: AsyncSambaNova) -> None:
        response = await async_client.chat.completions.with_raw_response.create(
            messages=[
                {
                    "content": "create a poem using palindromes",
                    "role": "user",
                }
            ],
            model="gpt-oss-120b",
            stream=True,
        )

        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stream = await response.parse()
        await stream.close()

    @parametrize
    async def test_streaming_response_create_overload_2(self, async_client: AsyncSambaNova) -> None:
        async with async_client.chat.completions.with_streaming_response.create(
            messages=[
                {
                    "content": "create a poem using palindromes",
                    "role": "user",
                }
            ],
            model="gpt-oss-120b",
            stream=True,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stream = await response.parse()
            await stream.close()

        assert cast(Any, response.is_closed) is True
