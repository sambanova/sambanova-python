# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Any, List, Union, Iterable, Optional, cast
from typing_extensions import Literal, overload

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import required_args, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._streaming import Stream, AsyncStream
from ...types.chat import completion_create_params
from ..._base_client import make_request_options
from ...types.chat.completion_create_response import CompletionCreateResponse
from ...types.chat.chat_completion_stream_response import ChatCompletionStreamResponse

__all__ = ["CompletionsResource", "AsyncCompletionsResource"]


class CompletionsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> CompletionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sambanova/sambanova-python#accessing-raw-response-data-eg-headers
        """
        return CompletionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CompletionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sambanova/sambanova-python#with_streaming_response
        """
        return CompletionsResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        *,
        messages: Iterable[completion_create_params.Message],
        model: Union[
            str,
            Literal[
                "DeepSeek-V3.1",
                "DeepSeek-V3.2",
                "GLM-5.3",
                "Meta-Llama-3.3-70B-Instruct",
                "MiniMax-M3",
                "MiniMax-M3.1-Flash",
                "Nemotron-3-Ultra",
                "Qwen3-235B-A22B-Instruct-2507",
                "gemma-4-31B-it",
                "gpt-oss-120b",
            ],
        ],
        audio: Optional[object] | Omit = omit,
        chat_template_kwargs: Optional[completion_create_params.ChatTemplateKwargs] | Omit = omit,
        enable_queue_metrics: Optional[bool] | Omit = omit,
        frequency_penalty: Optional[Literal[0]] | Omit = omit,
        function_call: Optional[Literal["none", "auto"]] | Omit = omit,
        functions: Optional[Iterable[object]] | Omit = omit,
        ignore_eos: Optional[bool] | Omit = omit,
        logit_bias: Optional[object] | Omit = omit,
        logprobs: Optional[bool] | Omit = omit,
        max_completion_tokens: Optional[int] | Omit = omit,
        max_tokens: Optional[int] | Omit = omit,
        metadata: Optional[object] | Omit = omit,
        min_p: Optional[Literal[0]] | Omit = omit,
        min_tokens: Optional[Literal[0]] | Omit = omit,
        modalities: Optional[List[Literal["text"]]] | Omit = omit,
        moderation: Union[str, object, None] | Omit = omit,
        n: Optional[int] | Omit = omit,
        parallel_tool_calls: Optional[bool] | Omit = omit,
        prediction: Optional[object] | Omit = omit,
        presence_penalty: Optional[Literal[0]] | Omit = omit,
        prompt_cache_key: Optional[str] | Omit = omit,
        prompt_cache_options: Optional[object] | Omit = omit,
        prompt_cache_retention: Optional[str] | Omit = omit,
        reasoning_effort: Optional[Literal["minimal", "low", "medium", "high", "xhigh", "max"]] | Omit = omit,
        repetition_penalty: Optional[float] | Omit = omit,
        response_format: Optional[completion_create_params.ResponseFormat] | Omit = omit,
        safety_identifier: Optional[str] | Omit = omit,
        seed: Optional[int] | Omit = omit,
        service_tier: Optional[Literal["auto", "default"]] | Omit = omit,
        stop: Union[Optional[str], SequenceNotStr[str], None] | Omit = omit,
        stop_sequences: Union[str, SequenceNotStr[str], None] | Omit = omit,
        store: Optional[Literal[False]] | Omit = omit,
        stream: Optional[Literal[False]] | Omit = omit,
        stream_options: Optional[completion_create_params.StreamOptions] | Omit = omit,
        temperature: Optional[float] | Omit = omit,
        tool_choice: Optional[completion_create_params.ToolChoice] | Omit = omit,
        tools: Optional[Iterable[completion_create_params.Tool]] | Omit = omit,
        top_k: Optional[int] | Omit = omit,
        top_logprobs: Optional[int] | Omit = omit,
        top_p: Optional[float] | Omit = omit,
        user: Optional[str] | Omit = omit,
        verbosity: Optional[Literal["medium"]] | Omit = omit,
        web_search_options: Optional[object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CompletionCreateResponse:
        """
        Create chat-based completion

        Args:
          messages: A list of messages comprising the conversation so far.

          model: The model ID to use (e.g. gpt-oss-120b). See available
              [models](https://docs.sambanova.ai/docs/en/models/sambacloud-models)

          audio: Audio-output parameters. Accepted for OpenAI API compatibility; audio output is
              not supported. Only `null` (unset) is accepted.

          chat_template_kwargs: A dictionary of additional keyword arguments to pass into the chat template. Use
              this to provide extra context or parameters that the model's chat template can
              process. Keys must be strings; values may be any valid JSON type.

          enable_queue_metrics: If true, the response includes a `queue_metrics` object with queueing metrics
              for the request.

          frequency_penalty: Penalizes new tokens based on their existing frequency in the text so far. Not
              currently implemented; only `0` (the default) is accepted.

          function_call: Deprecated OpenAI field, replaced by `tool_choice`. Only `none` and `auto` are
              accepted; forcing a specific function is not implemented.

          functions: Deprecated OpenAI field, replaced by `tools`. Only an empty list is accepted;
              the deprecated function-calling mechanism is not implemented.

          ignore_eos: Whether to ignore the EOS token and continue generating tokens after the EOS
              token is generated.

          logit_bias: Modify the likelihood of specified tokens appearing in the generation. Accepts a
              JSON object that maps tokens (specified by their token ID in the model
              tokenizer) to an associated bias value from -100 to 100. Mathematically, the
              bias is added to the logits generated by the model prior to sampling. Values
              between -1 and 1 should decrease or increase likelihood of selection; values
              like -100 or 100 should result in a ban or exclusive selection of the relevant
              token.

          logprobs: Whether to return log probabilities of the output tokens or not. If true,
              returns the log probabilities of each output token returned in the `content` of
              `message`.

          max_completion_tokens: The maximum number of tokens that can be generated in the chat completion. The
              total length of input tokens and generated tokens is limited by the model's
              context length.

          max_tokens: The maximum number of tokens that can be generated in the chat completion. The
              total length of input tokens and generated tokens is limited by the model's
              context length.

          metadata: Request metadata. Accepted for OpenAI API compatibility; has no effect.

          min_p: Minimum-probability sampling floor. Not implemented; only `0` (the default) is
              accepted.

          min_tokens: Minimum number of tokens to generate. Not implemented; only `0` (the default) is
              accepted.

          modalities: Output modalities. Accepted for OpenAI API compatibility; only text output is
              generated.

          moderation: Moderation configuration. Accepted for OpenAI API compatibility; moderation is
              not implemented. Only `null` (unset) is accepted.

          n: How many completions to generate for each prompt. **Note:** Because this
              parameter generates many completions, it can quickly consume your token quota.
              Use carefully and ensure that you have reasonable settings for `max_tokens`.

          parallel_tool_calls: Whether to enable parallel function calling during tool use.

          prediction: Predicted-output configuration. Accepted for OpenAI API compatibility; has no
              effect.

          presence_penalty: Penalizes new tokens based on whether they appear in the text so far. Not
              currently implemented; only `0` (the default) is accepted.

          prompt_cache_key: Prompt-cache key. Accepted for OpenAI API compatibility; has no effect.

          prompt_cache_options: Prompt-cache options. Accepted for OpenAI API compatibility; has no effect.

          prompt_cache_retention: Prompt-cache retention. Accepted for OpenAI API compatibility; has no effect.

          reasoning_effort: Value specifying the amount of reasoning the model is allowed to do, increasing
              it will increase the number of output reasoning tokens generated by the model,
              but will improve quality of the responses. allowed values are 'minimal', 'low',
              'medium', 'high', 'xhigh', 'max'

          repetition_penalty: Penalizes repeated tokens. A value of 1.0 applies no penalty; values above 1.0
              discourage repetition. Only supported for some models (currently MiniMax and
              gpt-oss models); silently ignored on models that do not support it.

          response_format: An object specifying the format that the model must output. Setting to
              `{ "type": "json_object"}` enables JSON mode, which will check the message the
              model generates is valid JSON. **Important:** when using JSON mode, you **must**
              also instruct the model to produce JSON yourself via a system or user message.
              Setting to `{ "type": "json_schema", "json_schema": {<your_schema>}"}` enables
              JSON schema mode, which will check the message the model generates is valid
              object of type <your_schema>. Setting to `{ "type": "text"}` is equivalent to
              the default plain text generation

          safety_identifier: End-user identifier for safety monitoring. Accepted for OpenAI API
              compatibility; has no effect.

          seed: If specified, our system will make a best effort to sample deterministically,
              such that repeated requests with the same `seed` and parameters should return
              the same result. Determinism is not guaranteed, and you should refer to the
              `system_fingerprint` response parameter to monitor changes in the backend.

          service_tier: Service tier. Accepted for OpenAI API compatibility; differentiated service
              tiers are not implemented, so every request uses the same tier.

          stop: Sequences where the API will stop generating tokens. The returned text will not
              contain the stop sequence.

          stop_sequences: Sequences where the model stops generating the response. Same as `stop`.

          store: Whether to store the request. Accepted for OpenAI API compatibility; requests
              are not stored.

          stream: If set, partial message deltas will be sent. Tokens will be sent as data-only
              [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#Event_stream_format)
              as they become available, with the stream terminated by a `data: [DONE]`
              message.

          stream_options: Options for streaming response. Only set this when setting stream as true

          temperature: What sampling temperature to use, determines the degree of randomness in the
              response. between 0 and 2, Higher values like 0.8 will make the output more
              random, while lower values like 0.2 will make it more focused and deterministic.
              Is recommended altering this, top_p or top_k but not more than one of these.

          tool_choice: Controls which (if any) tool is called by the model. `none` means the model will
              not call any tool and instead generates a message. `auto` means the model can
              pick between generating a message or calling one or more tools. `required` means
              the model must call one or more tools. Specifying a particular tool via
              `{"type": "function", "function": {"name": "my_function"}}` forces the model to
              call that tool.

          tools: A list of tools the model may call. Use this to provide a list of functions the
              model may generate JSON inputs for.

          top_k: Amount limit of token choices. An alternative to sampling with temperature, the
              model considers the results of the first K tokens with higher probability. So 10
              means only the first 10 tokens with higher probability are considered. Is
              recommended altering this, top_p or temperature but not more than one of these.

          top_logprobs: An integer between 0 and 20 specifying the number of most likely tokens to
              return at each token position, each with an associated log probability.
              `logprobs` must be set to `true` if this parameter is used.

          top_p: Cumulative probability for token choices. An alternative to sampling with
              temperature, called nucleus sampling, where the model considers the results of
              the tokens with top_p probability mass. So 0.1 means only the tokens comprising
              the top 10% probability mass are considered. Is recommended altering this, top_k
              or temperature but not more than one of these.

          user: A unique identifier representing your end-user.

          verbosity: Response-verbosity hint. Accepted for OpenAI API compatibility; has no effect.

          web_search_options: Web-search configuration. Accepted for OpenAI API compatibility; built-in web
              search is not supported. Only `null` (unset) is accepted.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        *,
        messages: Iterable[completion_create_params.Message],
        model: Union[
            str,
            Literal[
                "DeepSeek-V3.1",
                "DeepSeek-V3.2",
                "GLM-5.3",
                "Meta-Llama-3.3-70B-Instruct",
                "MiniMax-M3",
                "MiniMax-M3.1-Flash",
                "Nemotron-3-Ultra",
                "Qwen3-235B-A22B-Instruct-2507",
                "gemma-4-31B-it",
                "gpt-oss-120b",
            ],
        ],
        stream: Literal[True],
        audio: Optional[object] | Omit = omit,
        chat_template_kwargs: Optional[completion_create_params.ChatTemplateKwargs] | Omit = omit,
        enable_queue_metrics: Optional[bool] | Omit = omit,
        frequency_penalty: Optional[Literal[0]] | Omit = omit,
        function_call: Optional[Literal["none", "auto"]] | Omit = omit,
        functions: Optional[Iterable[object]] | Omit = omit,
        ignore_eos: Optional[bool] | Omit = omit,
        logit_bias: Optional[object] | Omit = omit,
        logprobs: Optional[bool] | Omit = omit,
        max_completion_tokens: Optional[int] | Omit = omit,
        max_tokens: Optional[int] | Omit = omit,
        metadata: Optional[object] | Omit = omit,
        min_p: Optional[Literal[0]] | Omit = omit,
        min_tokens: Optional[Literal[0]] | Omit = omit,
        modalities: Optional[List[Literal["text"]]] | Omit = omit,
        moderation: Union[str, object, None] | Omit = omit,
        n: Optional[int] | Omit = omit,
        parallel_tool_calls: Optional[bool] | Omit = omit,
        prediction: Optional[object] | Omit = omit,
        presence_penalty: Optional[Literal[0]] | Omit = omit,
        prompt_cache_key: Optional[str] | Omit = omit,
        prompt_cache_options: Optional[object] | Omit = omit,
        prompt_cache_retention: Optional[str] | Omit = omit,
        reasoning_effort: Optional[Literal["minimal", "low", "medium", "high", "xhigh", "max"]] | Omit = omit,
        repetition_penalty: Optional[float] | Omit = omit,
        response_format: Optional[completion_create_params.ResponseFormat] | Omit = omit,
        safety_identifier: Optional[str] | Omit = omit,
        seed: Optional[int] | Omit = omit,
        service_tier: Optional[Literal["auto", "default"]] | Omit = omit,
        stop: Union[Optional[str], SequenceNotStr[str], None] | Omit = omit,
        stop_sequences: Union[str, SequenceNotStr[str], None] | Omit = omit,
        store: Optional[Literal[False]] | Omit = omit,
        stream_options: Optional[completion_create_params.StreamOptions] | Omit = omit,
        temperature: Optional[float] | Omit = omit,
        tool_choice: Optional[completion_create_params.ToolChoice] | Omit = omit,
        tools: Optional[Iterable[completion_create_params.Tool]] | Omit = omit,
        top_k: Optional[int] | Omit = omit,
        top_logprobs: Optional[int] | Omit = omit,
        top_p: Optional[float] | Omit = omit,
        user: Optional[str] | Omit = omit,
        verbosity: Optional[Literal["medium"]] | Omit = omit,
        web_search_options: Optional[object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Stream[ChatCompletionStreamResponse]:
        """
        Create chat-based completion

        Args:
          messages: A list of messages comprising the conversation so far.

          model: The model ID to use (e.g. gpt-oss-120b). See available
              [models](https://docs.sambanova.ai/docs/en/models/sambacloud-models)

          stream: If set, partial message deltas will be sent. Tokens will be sent as data-only
              [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#Event_stream_format)
              as they become available, with the stream terminated by a `data: [DONE]`
              message.

          audio: Audio-output parameters. Accepted for OpenAI API compatibility; audio output is
              not supported. Only `null` (unset) is accepted.

          chat_template_kwargs: A dictionary of additional keyword arguments to pass into the chat template. Use
              this to provide extra context or parameters that the model's chat template can
              process. Keys must be strings; values may be any valid JSON type.

          enable_queue_metrics: If true, the response includes a `queue_metrics` object with queueing metrics
              for the request.

          frequency_penalty: Penalizes new tokens based on their existing frequency in the text so far. Not
              currently implemented; only `0` (the default) is accepted.

          function_call: Deprecated OpenAI field, replaced by `tool_choice`. Only `none` and `auto` are
              accepted; forcing a specific function is not implemented.

          functions: Deprecated OpenAI field, replaced by `tools`. Only an empty list is accepted;
              the deprecated function-calling mechanism is not implemented.

          ignore_eos: Whether to ignore the EOS token and continue generating tokens after the EOS
              token is generated.

          logit_bias: Modify the likelihood of specified tokens appearing in the generation. Accepts a
              JSON object that maps tokens (specified by their token ID in the model
              tokenizer) to an associated bias value from -100 to 100. Mathematically, the
              bias is added to the logits generated by the model prior to sampling. Values
              between -1 and 1 should decrease or increase likelihood of selection; values
              like -100 or 100 should result in a ban or exclusive selection of the relevant
              token.

          logprobs: Whether to return log probabilities of the output tokens or not. If true,
              returns the log probabilities of each output token returned in the `content` of
              `message`.

          max_completion_tokens: The maximum number of tokens that can be generated in the chat completion. The
              total length of input tokens and generated tokens is limited by the model's
              context length.

          max_tokens: The maximum number of tokens that can be generated in the chat completion. The
              total length of input tokens and generated tokens is limited by the model's
              context length.

          metadata: Request metadata. Accepted for OpenAI API compatibility; has no effect.

          min_p: Minimum-probability sampling floor. Not implemented; only `0` (the default) is
              accepted.

          min_tokens: Minimum number of tokens to generate. Not implemented; only `0` (the default) is
              accepted.

          modalities: Output modalities. Accepted for OpenAI API compatibility; only text output is
              generated.

          moderation: Moderation configuration. Accepted for OpenAI API compatibility; moderation is
              not implemented. Only `null` (unset) is accepted.

          n: How many completions to generate for each prompt. **Note:** Because this
              parameter generates many completions, it can quickly consume your token quota.
              Use carefully and ensure that you have reasonable settings for `max_tokens`.

          parallel_tool_calls: Whether to enable parallel function calling during tool use.

          prediction: Predicted-output configuration. Accepted for OpenAI API compatibility; has no
              effect.

          presence_penalty: Penalizes new tokens based on whether they appear in the text so far. Not
              currently implemented; only `0` (the default) is accepted.

          prompt_cache_key: Prompt-cache key. Accepted for OpenAI API compatibility; has no effect.

          prompt_cache_options: Prompt-cache options. Accepted for OpenAI API compatibility; has no effect.

          prompt_cache_retention: Prompt-cache retention. Accepted for OpenAI API compatibility; has no effect.

          reasoning_effort: Value specifying the amount of reasoning the model is allowed to do, increasing
              it will increase the number of output reasoning tokens generated by the model,
              but will improve quality of the responses. allowed values are 'minimal', 'low',
              'medium', 'high', 'xhigh', 'max'

          repetition_penalty: Penalizes repeated tokens. A value of 1.0 applies no penalty; values above 1.0
              discourage repetition. Only supported for some models (currently MiniMax and
              gpt-oss models); silently ignored on models that do not support it.

          response_format: An object specifying the format that the model must output. Setting to
              `{ "type": "json_object"}` enables JSON mode, which will check the message the
              model generates is valid JSON. **Important:** when using JSON mode, you **must**
              also instruct the model to produce JSON yourself via a system or user message.
              Setting to `{ "type": "json_schema", "json_schema": {<your_schema>}"}` enables
              JSON schema mode, which will check the message the model generates is valid
              object of type <your_schema>. Setting to `{ "type": "text"}` is equivalent to
              the default plain text generation

          safety_identifier: End-user identifier for safety monitoring. Accepted for OpenAI API
              compatibility; has no effect.

          seed: If specified, our system will make a best effort to sample deterministically,
              such that repeated requests with the same `seed` and parameters should return
              the same result. Determinism is not guaranteed, and you should refer to the
              `system_fingerprint` response parameter to monitor changes in the backend.

          service_tier: Service tier. Accepted for OpenAI API compatibility; differentiated service
              tiers are not implemented, so every request uses the same tier.

          stop: Sequences where the API will stop generating tokens. The returned text will not
              contain the stop sequence.

          stop_sequences: Sequences where the model stops generating the response. Same as `stop`.

          store: Whether to store the request. Accepted for OpenAI API compatibility; requests
              are not stored.

          stream_options: Options for streaming response. Only set this when setting stream as true

          temperature: What sampling temperature to use, determines the degree of randomness in the
              response. between 0 and 2, Higher values like 0.8 will make the output more
              random, while lower values like 0.2 will make it more focused and deterministic.
              Is recommended altering this, top_p or top_k but not more than one of these.

          tool_choice: Controls which (if any) tool is called by the model. `none` means the model will
              not call any tool and instead generates a message. `auto` means the model can
              pick between generating a message or calling one or more tools. `required` means
              the model must call one or more tools. Specifying a particular tool via
              `{"type": "function", "function": {"name": "my_function"}}` forces the model to
              call that tool.

          tools: A list of tools the model may call. Use this to provide a list of functions the
              model may generate JSON inputs for.

          top_k: Amount limit of token choices. An alternative to sampling with temperature, the
              model considers the results of the first K tokens with higher probability. So 10
              means only the first 10 tokens with higher probability are considered. Is
              recommended altering this, top_p or temperature but not more than one of these.

          top_logprobs: An integer between 0 and 20 specifying the number of most likely tokens to
              return at each token position, each with an associated log probability.
              `logprobs` must be set to `true` if this parameter is used.

          top_p: Cumulative probability for token choices. An alternative to sampling with
              temperature, called nucleus sampling, where the model considers the results of
              the tokens with top_p probability mass. So 0.1 means only the tokens comprising
              the top 10% probability mass are considered. Is recommended altering this, top_k
              or temperature but not more than one of these.

          user: A unique identifier representing your end-user.

          verbosity: Response-verbosity hint. Accepted for OpenAI API compatibility; has no effect.

          web_search_options: Web-search configuration. Accepted for OpenAI API compatibility; built-in web
              search is not supported. Only `null` (unset) is accepted.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        *,
        messages: Iterable[completion_create_params.Message],
        model: Union[
            str,
            Literal[
                "DeepSeek-V3.1",
                "DeepSeek-V3.2",
                "GLM-5.3",
                "Meta-Llama-3.3-70B-Instruct",
                "MiniMax-M3",
                "MiniMax-M3.1-Flash",
                "Nemotron-3-Ultra",
                "Qwen3-235B-A22B-Instruct-2507",
                "gemma-4-31B-it",
                "gpt-oss-120b",
            ],
        ],
        stream: bool,
        audio: Optional[object] | Omit = omit,
        chat_template_kwargs: Optional[completion_create_params.ChatTemplateKwargs] | Omit = omit,
        enable_queue_metrics: Optional[bool] | Omit = omit,
        frequency_penalty: Optional[Literal[0]] | Omit = omit,
        function_call: Optional[Literal["none", "auto"]] | Omit = omit,
        functions: Optional[Iterable[object]] | Omit = omit,
        ignore_eos: Optional[bool] | Omit = omit,
        logit_bias: Optional[object] | Omit = omit,
        logprobs: Optional[bool] | Omit = omit,
        max_completion_tokens: Optional[int] | Omit = omit,
        max_tokens: Optional[int] | Omit = omit,
        metadata: Optional[object] | Omit = omit,
        min_p: Optional[Literal[0]] | Omit = omit,
        min_tokens: Optional[Literal[0]] | Omit = omit,
        modalities: Optional[List[Literal["text"]]] | Omit = omit,
        moderation: Union[str, object, None] | Omit = omit,
        n: Optional[int] | Omit = omit,
        parallel_tool_calls: Optional[bool] | Omit = omit,
        prediction: Optional[object] | Omit = omit,
        presence_penalty: Optional[Literal[0]] | Omit = omit,
        prompt_cache_key: Optional[str] | Omit = omit,
        prompt_cache_options: Optional[object] | Omit = omit,
        prompt_cache_retention: Optional[str] | Omit = omit,
        reasoning_effort: Optional[Literal["minimal", "low", "medium", "high", "xhigh", "max"]] | Omit = omit,
        repetition_penalty: Optional[float] | Omit = omit,
        response_format: Optional[completion_create_params.ResponseFormat] | Omit = omit,
        safety_identifier: Optional[str] | Omit = omit,
        seed: Optional[int] | Omit = omit,
        service_tier: Optional[Literal["auto", "default"]] | Omit = omit,
        stop: Union[Optional[str], SequenceNotStr[str], None] | Omit = omit,
        stop_sequences: Union[str, SequenceNotStr[str], None] | Omit = omit,
        store: Optional[Literal[False]] | Omit = omit,
        stream_options: Optional[completion_create_params.StreamOptions] | Omit = omit,
        temperature: Optional[float] | Omit = omit,
        tool_choice: Optional[completion_create_params.ToolChoice] | Omit = omit,
        tools: Optional[Iterable[completion_create_params.Tool]] | Omit = omit,
        top_k: Optional[int] | Omit = omit,
        top_logprobs: Optional[int] | Omit = omit,
        top_p: Optional[float] | Omit = omit,
        user: Optional[str] | Omit = omit,
        verbosity: Optional[Literal["medium"]] | Omit = omit,
        web_search_options: Optional[object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CompletionCreateResponse | Stream[ChatCompletionStreamResponse]:
        """
        Create chat-based completion

        Args:
          messages: A list of messages comprising the conversation so far.

          model: The model ID to use (e.g. gpt-oss-120b). See available
              [models](https://docs.sambanova.ai/docs/en/models/sambacloud-models)

          stream: If set, partial message deltas will be sent. Tokens will be sent as data-only
              [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#Event_stream_format)
              as they become available, with the stream terminated by a `data: [DONE]`
              message.

          audio: Audio-output parameters. Accepted for OpenAI API compatibility; audio output is
              not supported. Only `null` (unset) is accepted.

          chat_template_kwargs: A dictionary of additional keyword arguments to pass into the chat template. Use
              this to provide extra context or parameters that the model's chat template can
              process. Keys must be strings; values may be any valid JSON type.

          enable_queue_metrics: If true, the response includes a `queue_metrics` object with queueing metrics
              for the request.

          frequency_penalty: Penalizes new tokens based on their existing frequency in the text so far. Not
              currently implemented; only `0` (the default) is accepted.

          function_call: Deprecated OpenAI field, replaced by `tool_choice`. Only `none` and `auto` are
              accepted; forcing a specific function is not implemented.

          functions: Deprecated OpenAI field, replaced by `tools`. Only an empty list is accepted;
              the deprecated function-calling mechanism is not implemented.

          ignore_eos: Whether to ignore the EOS token and continue generating tokens after the EOS
              token is generated.

          logit_bias: Modify the likelihood of specified tokens appearing in the generation. Accepts a
              JSON object that maps tokens (specified by their token ID in the model
              tokenizer) to an associated bias value from -100 to 100. Mathematically, the
              bias is added to the logits generated by the model prior to sampling. Values
              between -1 and 1 should decrease or increase likelihood of selection; values
              like -100 or 100 should result in a ban or exclusive selection of the relevant
              token.

          logprobs: Whether to return log probabilities of the output tokens or not. If true,
              returns the log probabilities of each output token returned in the `content` of
              `message`.

          max_completion_tokens: The maximum number of tokens that can be generated in the chat completion. The
              total length of input tokens and generated tokens is limited by the model's
              context length.

          max_tokens: The maximum number of tokens that can be generated in the chat completion. The
              total length of input tokens and generated tokens is limited by the model's
              context length.

          metadata: Request metadata. Accepted for OpenAI API compatibility; has no effect.

          min_p: Minimum-probability sampling floor. Not implemented; only `0` (the default) is
              accepted.

          min_tokens: Minimum number of tokens to generate. Not implemented; only `0` (the default) is
              accepted.

          modalities: Output modalities. Accepted for OpenAI API compatibility; only text output is
              generated.

          moderation: Moderation configuration. Accepted for OpenAI API compatibility; moderation is
              not implemented. Only `null` (unset) is accepted.

          n: How many completions to generate for each prompt. **Note:** Because this
              parameter generates many completions, it can quickly consume your token quota.
              Use carefully and ensure that you have reasonable settings for `max_tokens`.

          parallel_tool_calls: Whether to enable parallel function calling during tool use.

          prediction: Predicted-output configuration. Accepted for OpenAI API compatibility; has no
              effect.

          presence_penalty: Penalizes new tokens based on whether they appear in the text so far. Not
              currently implemented; only `0` (the default) is accepted.

          prompt_cache_key: Prompt-cache key. Accepted for OpenAI API compatibility; has no effect.

          prompt_cache_options: Prompt-cache options. Accepted for OpenAI API compatibility; has no effect.

          prompt_cache_retention: Prompt-cache retention. Accepted for OpenAI API compatibility; has no effect.

          reasoning_effort: Value specifying the amount of reasoning the model is allowed to do, increasing
              it will increase the number of output reasoning tokens generated by the model,
              but will improve quality of the responses. allowed values are 'minimal', 'low',
              'medium', 'high', 'xhigh', 'max'

          repetition_penalty: Penalizes repeated tokens. A value of 1.0 applies no penalty; values above 1.0
              discourage repetition. Only supported for some models (currently MiniMax and
              gpt-oss models); silently ignored on models that do not support it.

          response_format: An object specifying the format that the model must output. Setting to
              `{ "type": "json_object"}` enables JSON mode, which will check the message the
              model generates is valid JSON. **Important:** when using JSON mode, you **must**
              also instruct the model to produce JSON yourself via a system or user message.
              Setting to `{ "type": "json_schema", "json_schema": {<your_schema>}"}` enables
              JSON schema mode, which will check the message the model generates is valid
              object of type <your_schema>. Setting to `{ "type": "text"}` is equivalent to
              the default plain text generation

          safety_identifier: End-user identifier for safety monitoring. Accepted for OpenAI API
              compatibility; has no effect.

          seed: If specified, our system will make a best effort to sample deterministically,
              such that repeated requests with the same `seed` and parameters should return
              the same result. Determinism is not guaranteed, and you should refer to the
              `system_fingerprint` response parameter to monitor changes in the backend.

          service_tier: Service tier. Accepted for OpenAI API compatibility; differentiated service
              tiers are not implemented, so every request uses the same tier.

          stop: Sequences where the API will stop generating tokens. The returned text will not
              contain the stop sequence.

          stop_sequences: Sequences where the model stops generating the response. Same as `stop`.

          store: Whether to store the request. Accepted for OpenAI API compatibility; requests
              are not stored.

          stream_options: Options for streaming response. Only set this when setting stream as true

          temperature: What sampling temperature to use, determines the degree of randomness in the
              response. between 0 and 2, Higher values like 0.8 will make the output more
              random, while lower values like 0.2 will make it more focused and deterministic.
              Is recommended altering this, top_p or top_k but not more than one of these.

          tool_choice: Controls which (if any) tool is called by the model. `none` means the model will
              not call any tool and instead generates a message. `auto` means the model can
              pick between generating a message or calling one or more tools. `required` means
              the model must call one or more tools. Specifying a particular tool via
              `{"type": "function", "function": {"name": "my_function"}}` forces the model to
              call that tool.

          tools: A list of tools the model may call. Use this to provide a list of functions the
              model may generate JSON inputs for.

          top_k: Amount limit of token choices. An alternative to sampling with temperature, the
              model considers the results of the first K tokens with higher probability. So 10
              means only the first 10 tokens with higher probability are considered. Is
              recommended altering this, top_p or temperature but not more than one of these.

          top_logprobs: An integer between 0 and 20 specifying the number of most likely tokens to
              return at each token position, each with an associated log probability.
              `logprobs` must be set to `true` if this parameter is used.

          top_p: Cumulative probability for token choices. An alternative to sampling with
              temperature, called nucleus sampling, where the model considers the results of
              the tokens with top_p probability mass. So 0.1 means only the tokens comprising
              the top 10% probability mass are considered. Is recommended altering this, top_k
              or temperature but not more than one of these.

          user: A unique identifier representing your end-user.

          verbosity: Response-verbosity hint. Accepted for OpenAI API compatibility; has no effect.

          web_search_options: Web-search configuration. Accepted for OpenAI API compatibility; built-in web
              search is not supported. Only `null` (unset) is accepted.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["messages", "model"], ["messages", "model", "stream"])
    def create(
        self,
        *,
        messages: Iterable[completion_create_params.Message],
        model: Union[
            str,
            Literal[
                "DeepSeek-V3.1",
                "DeepSeek-V3.2",
                "GLM-5.3",
                "Meta-Llama-3.3-70B-Instruct",
                "MiniMax-M3",
                "MiniMax-M3.1-Flash",
                "Nemotron-3-Ultra",
                "Qwen3-235B-A22B-Instruct-2507",
                "gemma-4-31B-it",
                "gpt-oss-120b",
            ],
        ],
        audio: Optional[object] | Omit = omit,
        chat_template_kwargs: Optional[completion_create_params.ChatTemplateKwargs] | Omit = omit,
        enable_queue_metrics: Optional[bool] | Omit = omit,
        frequency_penalty: Optional[Literal[0]] | Omit = omit,
        function_call: Optional[Literal["none", "auto"]] | Omit = omit,
        functions: Optional[Iterable[object]] | Omit = omit,
        ignore_eos: Optional[bool] | Omit = omit,
        logit_bias: Optional[object] | Omit = omit,
        logprobs: Optional[bool] | Omit = omit,
        max_completion_tokens: Optional[int] | Omit = omit,
        max_tokens: Optional[int] | Omit = omit,
        metadata: Optional[object] | Omit = omit,
        min_p: Optional[Literal[0]] | Omit = omit,
        min_tokens: Optional[Literal[0]] | Omit = omit,
        modalities: Optional[List[Literal["text"]]] | Omit = omit,
        moderation: Union[str, object, None] | Omit = omit,
        n: Optional[int] | Omit = omit,
        parallel_tool_calls: Optional[bool] | Omit = omit,
        prediction: Optional[object] | Omit = omit,
        presence_penalty: Optional[Literal[0]] | Omit = omit,
        prompt_cache_key: Optional[str] | Omit = omit,
        prompt_cache_options: Optional[object] | Omit = omit,
        prompt_cache_retention: Optional[str] | Omit = omit,
        reasoning_effort: Optional[Literal["minimal", "low", "medium", "high", "xhigh", "max"]] | Omit = omit,
        repetition_penalty: Optional[float] | Omit = omit,
        response_format: Optional[completion_create_params.ResponseFormat] | Omit = omit,
        safety_identifier: Optional[str] | Omit = omit,
        seed: Optional[int] | Omit = omit,
        service_tier: Optional[Literal["auto", "default"]] | Omit = omit,
        stop: Union[Optional[str], SequenceNotStr[str], None] | Omit = omit,
        stop_sequences: Union[str, SequenceNotStr[str], None] | Omit = omit,
        store: Optional[Literal[False]] | Omit = omit,
        stream: Optional[Literal[False]] | Literal[True] | Omit = omit,
        stream_options: Optional[completion_create_params.StreamOptions] | Omit = omit,
        temperature: Optional[float] | Omit = omit,
        tool_choice: Optional[completion_create_params.ToolChoice] | Omit = omit,
        tools: Optional[Iterable[completion_create_params.Tool]] | Omit = omit,
        top_k: Optional[int] | Omit = omit,
        top_logprobs: Optional[int] | Omit = omit,
        top_p: Optional[float] | Omit = omit,
        user: Optional[str] | Omit = omit,
        verbosity: Optional[Literal["medium"]] | Omit = omit,
        web_search_options: Optional[object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CompletionCreateResponse | Stream[ChatCompletionStreamResponse]:
        return self._post(
            "/chat/completions",
            body=maybe_transform(
                {
                    "messages": messages,
                    "model": model,
                    "audio": audio,
                    "chat_template_kwargs": chat_template_kwargs,
                    "enable_queue_metrics": enable_queue_metrics,
                    "frequency_penalty": frequency_penalty,
                    "function_call": function_call,
                    "functions": functions,
                    "ignore_eos": ignore_eos,
                    "logit_bias": logit_bias,
                    "logprobs": logprobs,
                    "max_completion_tokens": max_completion_tokens,
                    "max_tokens": max_tokens,
                    "metadata": metadata,
                    "min_p": min_p,
                    "min_tokens": min_tokens,
                    "modalities": modalities,
                    "moderation": moderation,
                    "n": n,
                    "parallel_tool_calls": parallel_tool_calls,
                    "prediction": prediction,
                    "presence_penalty": presence_penalty,
                    "prompt_cache_key": prompt_cache_key,
                    "prompt_cache_options": prompt_cache_options,
                    "prompt_cache_retention": prompt_cache_retention,
                    "reasoning_effort": reasoning_effort,
                    "repetition_penalty": repetition_penalty,
                    "response_format": response_format,
                    "safety_identifier": safety_identifier,
                    "seed": seed,
                    "service_tier": service_tier,
                    "stop": stop,
                    "stop_sequences": stop_sequences,
                    "store": store,
                    "stream": stream,
                    "stream_options": stream_options,
                    "temperature": temperature,
                    "tool_choice": tool_choice,
                    "tools": tools,
                    "top_k": top_k,
                    "top_logprobs": top_logprobs,
                    "top_p": top_p,
                    "user": user,
                    "verbosity": verbosity,
                    "web_search_options": web_search_options,
                },
                completion_create_params.CompletionCreateParamsStreaming
                if stream
                else completion_create_params.CompletionCreateParamsNonStreaming,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=cast(
                Any, CompletionCreateResponse
            ),  # Union types cannot be passed in as arguments in the type system
            stream=stream or False,
            stream_cls=Stream[ChatCompletionStreamResponse],
        )


class AsyncCompletionsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncCompletionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sambanova/sambanova-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCompletionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCompletionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sambanova/sambanova-python#with_streaming_response
        """
        return AsyncCompletionsResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        *,
        messages: Iterable[completion_create_params.Message],
        model: Union[
            str,
            Literal[
                "DeepSeek-V3.1",
                "DeepSeek-V3.2",
                "GLM-5.3",
                "Meta-Llama-3.3-70B-Instruct",
                "MiniMax-M3",
                "MiniMax-M3.1-Flash",
                "Nemotron-3-Ultra",
                "Qwen3-235B-A22B-Instruct-2507",
                "gemma-4-31B-it",
                "gpt-oss-120b",
            ],
        ],
        audio: Optional[object] | Omit = omit,
        chat_template_kwargs: Optional[completion_create_params.ChatTemplateKwargs] | Omit = omit,
        enable_queue_metrics: Optional[bool] | Omit = omit,
        frequency_penalty: Optional[Literal[0]] | Omit = omit,
        function_call: Optional[Literal["none", "auto"]] | Omit = omit,
        functions: Optional[Iterable[object]] | Omit = omit,
        ignore_eos: Optional[bool] | Omit = omit,
        logit_bias: Optional[object] | Omit = omit,
        logprobs: Optional[bool] | Omit = omit,
        max_completion_tokens: Optional[int] | Omit = omit,
        max_tokens: Optional[int] | Omit = omit,
        metadata: Optional[object] | Omit = omit,
        min_p: Optional[Literal[0]] | Omit = omit,
        min_tokens: Optional[Literal[0]] | Omit = omit,
        modalities: Optional[List[Literal["text"]]] | Omit = omit,
        moderation: Union[str, object, None] | Omit = omit,
        n: Optional[int] | Omit = omit,
        parallel_tool_calls: Optional[bool] | Omit = omit,
        prediction: Optional[object] | Omit = omit,
        presence_penalty: Optional[Literal[0]] | Omit = omit,
        prompt_cache_key: Optional[str] | Omit = omit,
        prompt_cache_options: Optional[object] | Omit = omit,
        prompt_cache_retention: Optional[str] | Omit = omit,
        reasoning_effort: Optional[Literal["minimal", "low", "medium", "high", "xhigh", "max"]] | Omit = omit,
        repetition_penalty: Optional[float] | Omit = omit,
        response_format: Optional[completion_create_params.ResponseFormat] | Omit = omit,
        safety_identifier: Optional[str] | Omit = omit,
        seed: Optional[int] | Omit = omit,
        service_tier: Optional[Literal["auto", "default"]] | Omit = omit,
        stop: Union[Optional[str], SequenceNotStr[str], None] | Omit = omit,
        stop_sequences: Union[str, SequenceNotStr[str], None] | Omit = omit,
        store: Optional[Literal[False]] | Omit = omit,
        stream: Optional[Literal[False]] | Omit = omit,
        stream_options: Optional[completion_create_params.StreamOptions] | Omit = omit,
        temperature: Optional[float] | Omit = omit,
        tool_choice: Optional[completion_create_params.ToolChoice] | Omit = omit,
        tools: Optional[Iterable[completion_create_params.Tool]] | Omit = omit,
        top_k: Optional[int] | Omit = omit,
        top_logprobs: Optional[int] | Omit = omit,
        top_p: Optional[float] | Omit = omit,
        user: Optional[str] | Omit = omit,
        verbosity: Optional[Literal["medium"]] | Omit = omit,
        web_search_options: Optional[object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CompletionCreateResponse:
        """
        Create chat-based completion

        Args:
          messages: A list of messages comprising the conversation so far.

          model: The model ID to use (e.g. gpt-oss-120b). See available
              [models](https://docs.sambanova.ai/docs/en/models/sambacloud-models)

          audio: Audio-output parameters. Accepted for OpenAI API compatibility; audio output is
              not supported. Only `null` (unset) is accepted.

          chat_template_kwargs: A dictionary of additional keyword arguments to pass into the chat template. Use
              this to provide extra context or parameters that the model's chat template can
              process. Keys must be strings; values may be any valid JSON type.

          enable_queue_metrics: If true, the response includes a `queue_metrics` object with queueing metrics
              for the request.

          frequency_penalty: Penalizes new tokens based on their existing frequency in the text so far. Not
              currently implemented; only `0` (the default) is accepted.

          function_call: Deprecated OpenAI field, replaced by `tool_choice`. Only `none` and `auto` are
              accepted; forcing a specific function is not implemented.

          functions: Deprecated OpenAI field, replaced by `tools`. Only an empty list is accepted;
              the deprecated function-calling mechanism is not implemented.

          ignore_eos: Whether to ignore the EOS token and continue generating tokens after the EOS
              token is generated.

          logit_bias: Modify the likelihood of specified tokens appearing in the generation. Accepts a
              JSON object that maps tokens (specified by their token ID in the model
              tokenizer) to an associated bias value from -100 to 100. Mathematically, the
              bias is added to the logits generated by the model prior to sampling. Values
              between -1 and 1 should decrease or increase likelihood of selection; values
              like -100 or 100 should result in a ban or exclusive selection of the relevant
              token.

          logprobs: Whether to return log probabilities of the output tokens or not. If true,
              returns the log probabilities of each output token returned in the `content` of
              `message`.

          max_completion_tokens: The maximum number of tokens that can be generated in the chat completion. The
              total length of input tokens and generated tokens is limited by the model's
              context length.

          max_tokens: The maximum number of tokens that can be generated in the chat completion. The
              total length of input tokens and generated tokens is limited by the model's
              context length.

          metadata: Request metadata. Accepted for OpenAI API compatibility; has no effect.

          min_p: Minimum-probability sampling floor. Not implemented; only `0` (the default) is
              accepted.

          min_tokens: Minimum number of tokens to generate. Not implemented; only `0` (the default) is
              accepted.

          modalities: Output modalities. Accepted for OpenAI API compatibility; only text output is
              generated.

          moderation: Moderation configuration. Accepted for OpenAI API compatibility; moderation is
              not implemented. Only `null` (unset) is accepted.

          n: How many completions to generate for each prompt. **Note:** Because this
              parameter generates many completions, it can quickly consume your token quota.
              Use carefully and ensure that you have reasonable settings for `max_tokens`.

          parallel_tool_calls: Whether to enable parallel function calling during tool use.

          prediction: Predicted-output configuration. Accepted for OpenAI API compatibility; has no
              effect.

          presence_penalty: Penalizes new tokens based on whether they appear in the text so far. Not
              currently implemented; only `0` (the default) is accepted.

          prompt_cache_key: Prompt-cache key. Accepted for OpenAI API compatibility; has no effect.

          prompt_cache_options: Prompt-cache options. Accepted for OpenAI API compatibility; has no effect.

          prompt_cache_retention: Prompt-cache retention. Accepted for OpenAI API compatibility; has no effect.

          reasoning_effort: Value specifying the amount of reasoning the model is allowed to do, increasing
              it will increase the number of output reasoning tokens generated by the model,
              but will improve quality of the responses. allowed values are 'minimal', 'low',
              'medium', 'high', 'xhigh', 'max'

          repetition_penalty: Penalizes repeated tokens. A value of 1.0 applies no penalty; values above 1.0
              discourage repetition. Only supported for some models (currently MiniMax and
              gpt-oss models); silently ignored on models that do not support it.

          response_format: An object specifying the format that the model must output. Setting to
              `{ "type": "json_object"}` enables JSON mode, which will check the message the
              model generates is valid JSON. **Important:** when using JSON mode, you **must**
              also instruct the model to produce JSON yourself via a system or user message.
              Setting to `{ "type": "json_schema", "json_schema": {<your_schema>}"}` enables
              JSON schema mode, which will check the message the model generates is valid
              object of type <your_schema>. Setting to `{ "type": "text"}` is equivalent to
              the default plain text generation

          safety_identifier: End-user identifier for safety monitoring. Accepted for OpenAI API
              compatibility; has no effect.

          seed: If specified, our system will make a best effort to sample deterministically,
              such that repeated requests with the same `seed` and parameters should return
              the same result. Determinism is not guaranteed, and you should refer to the
              `system_fingerprint` response parameter to monitor changes in the backend.

          service_tier: Service tier. Accepted for OpenAI API compatibility; differentiated service
              tiers are not implemented, so every request uses the same tier.

          stop: Sequences where the API will stop generating tokens. The returned text will not
              contain the stop sequence.

          stop_sequences: Sequences where the model stops generating the response. Same as `stop`.

          store: Whether to store the request. Accepted for OpenAI API compatibility; requests
              are not stored.

          stream: If set, partial message deltas will be sent. Tokens will be sent as data-only
              [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#Event_stream_format)
              as they become available, with the stream terminated by a `data: [DONE]`
              message.

          stream_options: Options for streaming response. Only set this when setting stream as true

          temperature: What sampling temperature to use, determines the degree of randomness in the
              response. between 0 and 2, Higher values like 0.8 will make the output more
              random, while lower values like 0.2 will make it more focused and deterministic.
              Is recommended altering this, top_p or top_k but not more than one of these.

          tool_choice: Controls which (if any) tool is called by the model. `none` means the model will
              not call any tool and instead generates a message. `auto` means the model can
              pick between generating a message or calling one or more tools. `required` means
              the model must call one or more tools. Specifying a particular tool via
              `{"type": "function", "function": {"name": "my_function"}}` forces the model to
              call that tool.

          tools: A list of tools the model may call. Use this to provide a list of functions the
              model may generate JSON inputs for.

          top_k: Amount limit of token choices. An alternative to sampling with temperature, the
              model considers the results of the first K tokens with higher probability. So 10
              means only the first 10 tokens with higher probability are considered. Is
              recommended altering this, top_p or temperature but not more than one of these.

          top_logprobs: An integer between 0 and 20 specifying the number of most likely tokens to
              return at each token position, each with an associated log probability.
              `logprobs` must be set to `true` if this parameter is used.

          top_p: Cumulative probability for token choices. An alternative to sampling with
              temperature, called nucleus sampling, where the model considers the results of
              the tokens with top_p probability mass. So 0.1 means only the tokens comprising
              the top 10% probability mass are considered. Is recommended altering this, top_k
              or temperature but not more than one of these.

          user: A unique identifier representing your end-user.

          verbosity: Response-verbosity hint. Accepted for OpenAI API compatibility; has no effect.

          web_search_options: Web-search configuration. Accepted for OpenAI API compatibility; built-in web
              search is not supported. Only `null` (unset) is accepted.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        *,
        messages: Iterable[completion_create_params.Message],
        model: Union[
            str,
            Literal[
                "DeepSeek-V3.1",
                "DeepSeek-V3.2",
                "GLM-5.3",
                "Meta-Llama-3.3-70B-Instruct",
                "MiniMax-M3",
                "MiniMax-M3.1-Flash",
                "Nemotron-3-Ultra",
                "Qwen3-235B-A22B-Instruct-2507",
                "gemma-4-31B-it",
                "gpt-oss-120b",
            ],
        ],
        stream: Literal[True],
        audio: Optional[object] | Omit = omit,
        chat_template_kwargs: Optional[completion_create_params.ChatTemplateKwargs] | Omit = omit,
        enable_queue_metrics: Optional[bool] | Omit = omit,
        frequency_penalty: Optional[Literal[0]] | Omit = omit,
        function_call: Optional[Literal["none", "auto"]] | Omit = omit,
        functions: Optional[Iterable[object]] | Omit = omit,
        ignore_eos: Optional[bool] | Omit = omit,
        logit_bias: Optional[object] | Omit = omit,
        logprobs: Optional[bool] | Omit = omit,
        max_completion_tokens: Optional[int] | Omit = omit,
        max_tokens: Optional[int] | Omit = omit,
        metadata: Optional[object] | Omit = omit,
        min_p: Optional[Literal[0]] | Omit = omit,
        min_tokens: Optional[Literal[0]] | Omit = omit,
        modalities: Optional[List[Literal["text"]]] | Omit = omit,
        moderation: Union[str, object, None] | Omit = omit,
        n: Optional[int] | Omit = omit,
        parallel_tool_calls: Optional[bool] | Omit = omit,
        prediction: Optional[object] | Omit = omit,
        presence_penalty: Optional[Literal[0]] | Omit = omit,
        prompt_cache_key: Optional[str] | Omit = omit,
        prompt_cache_options: Optional[object] | Omit = omit,
        prompt_cache_retention: Optional[str] | Omit = omit,
        reasoning_effort: Optional[Literal["minimal", "low", "medium", "high", "xhigh", "max"]] | Omit = omit,
        repetition_penalty: Optional[float] | Omit = omit,
        response_format: Optional[completion_create_params.ResponseFormat] | Omit = omit,
        safety_identifier: Optional[str] | Omit = omit,
        seed: Optional[int] | Omit = omit,
        service_tier: Optional[Literal["auto", "default"]] | Omit = omit,
        stop: Union[Optional[str], SequenceNotStr[str], None] | Omit = omit,
        stop_sequences: Union[str, SequenceNotStr[str], None] | Omit = omit,
        store: Optional[Literal[False]] | Omit = omit,
        stream_options: Optional[completion_create_params.StreamOptions] | Omit = omit,
        temperature: Optional[float] | Omit = omit,
        tool_choice: Optional[completion_create_params.ToolChoice] | Omit = omit,
        tools: Optional[Iterable[completion_create_params.Tool]] | Omit = omit,
        top_k: Optional[int] | Omit = omit,
        top_logprobs: Optional[int] | Omit = omit,
        top_p: Optional[float] | Omit = omit,
        user: Optional[str] | Omit = omit,
        verbosity: Optional[Literal["medium"]] | Omit = omit,
        web_search_options: Optional[object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncStream[ChatCompletionStreamResponse]:
        """
        Create chat-based completion

        Args:
          messages: A list of messages comprising the conversation so far.

          model: The model ID to use (e.g. gpt-oss-120b). See available
              [models](https://docs.sambanova.ai/docs/en/models/sambacloud-models)

          stream: If set, partial message deltas will be sent. Tokens will be sent as data-only
              [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#Event_stream_format)
              as they become available, with the stream terminated by a `data: [DONE]`
              message.

          audio: Audio-output parameters. Accepted for OpenAI API compatibility; audio output is
              not supported. Only `null` (unset) is accepted.

          chat_template_kwargs: A dictionary of additional keyword arguments to pass into the chat template. Use
              this to provide extra context or parameters that the model's chat template can
              process. Keys must be strings; values may be any valid JSON type.

          enable_queue_metrics: If true, the response includes a `queue_metrics` object with queueing metrics
              for the request.

          frequency_penalty: Penalizes new tokens based on their existing frequency in the text so far. Not
              currently implemented; only `0` (the default) is accepted.

          function_call: Deprecated OpenAI field, replaced by `tool_choice`. Only `none` and `auto` are
              accepted; forcing a specific function is not implemented.

          functions: Deprecated OpenAI field, replaced by `tools`. Only an empty list is accepted;
              the deprecated function-calling mechanism is not implemented.

          ignore_eos: Whether to ignore the EOS token and continue generating tokens after the EOS
              token is generated.

          logit_bias: Modify the likelihood of specified tokens appearing in the generation. Accepts a
              JSON object that maps tokens (specified by their token ID in the model
              tokenizer) to an associated bias value from -100 to 100. Mathematically, the
              bias is added to the logits generated by the model prior to sampling. Values
              between -1 and 1 should decrease or increase likelihood of selection; values
              like -100 or 100 should result in a ban or exclusive selection of the relevant
              token.

          logprobs: Whether to return log probabilities of the output tokens or not. If true,
              returns the log probabilities of each output token returned in the `content` of
              `message`.

          max_completion_tokens: The maximum number of tokens that can be generated in the chat completion. The
              total length of input tokens and generated tokens is limited by the model's
              context length.

          max_tokens: The maximum number of tokens that can be generated in the chat completion. The
              total length of input tokens and generated tokens is limited by the model's
              context length.

          metadata: Request metadata. Accepted for OpenAI API compatibility; has no effect.

          min_p: Minimum-probability sampling floor. Not implemented; only `0` (the default) is
              accepted.

          min_tokens: Minimum number of tokens to generate. Not implemented; only `0` (the default) is
              accepted.

          modalities: Output modalities. Accepted for OpenAI API compatibility; only text output is
              generated.

          moderation: Moderation configuration. Accepted for OpenAI API compatibility; moderation is
              not implemented. Only `null` (unset) is accepted.

          n: How many completions to generate for each prompt. **Note:** Because this
              parameter generates many completions, it can quickly consume your token quota.
              Use carefully and ensure that you have reasonable settings for `max_tokens`.

          parallel_tool_calls: Whether to enable parallel function calling during tool use.

          prediction: Predicted-output configuration. Accepted for OpenAI API compatibility; has no
              effect.

          presence_penalty: Penalizes new tokens based on whether they appear in the text so far. Not
              currently implemented; only `0` (the default) is accepted.

          prompt_cache_key: Prompt-cache key. Accepted for OpenAI API compatibility; has no effect.

          prompt_cache_options: Prompt-cache options. Accepted for OpenAI API compatibility; has no effect.

          prompt_cache_retention: Prompt-cache retention. Accepted for OpenAI API compatibility; has no effect.

          reasoning_effort: Value specifying the amount of reasoning the model is allowed to do, increasing
              it will increase the number of output reasoning tokens generated by the model,
              but will improve quality of the responses. allowed values are 'minimal', 'low',
              'medium', 'high', 'xhigh', 'max'

          repetition_penalty: Penalizes repeated tokens. A value of 1.0 applies no penalty; values above 1.0
              discourage repetition. Only supported for some models (currently MiniMax and
              gpt-oss models); silently ignored on models that do not support it.

          response_format: An object specifying the format that the model must output. Setting to
              `{ "type": "json_object"}` enables JSON mode, which will check the message the
              model generates is valid JSON. **Important:** when using JSON mode, you **must**
              also instruct the model to produce JSON yourself via a system or user message.
              Setting to `{ "type": "json_schema", "json_schema": {<your_schema>}"}` enables
              JSON schema mode, which will check the message the model generates is valid
              object of type <your_schema>. Setting to `{ "type": "text"}` is equivalent to
              the default plain text generation

          safety_identifier: End-user identifier for safety monitoring. Accepted for OpenAI API
              compatibility; has no effect.

          seed: If specified, our system will make a best effort to sample deterministically,
              such that repeated requests with the same `seed` and parameters should return
              the same result. Determinism is not guaranteed, and you should refer to the
              `system_fingerprint` response parameter to monitor changes in the backend.

          service_tier: Service tier. Accepted for OpenAI API compatibility; differentiated service
              tiers are not implemented, so every request uses the same tier.

          stop: Sequences where the API will stop generating tokens. The returned text will not
              contain the stop sequence.

          stop_sequences: Sequences where the model stops generating the response. Same as `stop`.

          store: Whether to store the request. Accepted for OpenAI API compatibility; requests
              are not stored.

          stream_options: Options for streaming response. Only set this when setting stream as true

          temperature: What sampling temperature to use, determines the degree of randomness in the
              response. between 0 and 2, Higher values like 0.8 will make the output more
              random, while lower values like 0.2 will make it more focused and deterministic.
              Is recommended altering this, top_p or top_k but not more than one of these.

          tool_choice: Controls which (if any) tool is called by the model. `none` means the model will
              not call any tool and instead generates a message. `auto` means the model can
              pick between generating a message or calling one or more tools. `required` means
              the model must call one or more tools. Specifying a particular tool via
              `{"type": "function", "function": {"name": "my_function"}}` forces the model to
              call that tool.

          tools: A list of tools the model may call. Use this to provide a list of functions the
              model may generate JSON inputs for.

          top_k: Amount limit of token choices. An alternative to sampling with temperature, the
              model considers the results of the first K tokens with higher probability. So 10
              means only the first 10 tokens with higher probability are considered. Is
              recommended altering this, top_p or temperature but not more than one of these.

          top_logprobs: An integer between 0 and 20 specifying the number of most likely tokens to
              return at each token position, each with an associated log probability.
              `logprobs` must be set to `true` if this parameter is used.

          top_p: Cumulative probability for token choices. An alternative to sampling with
              temperature, called nucleus sampling, where the model considers the results of
              the tokens with top_p probability mass. So 0.1 means only the tokens comprising
              the top 10% probability mass are considered. Is recommended altering this, top_k
              or temperature but not more than one of these.

          user: A unique identifier representing your end-user.

          verbosity: Response-verbosity hint. Accepted for OpenAI API compatibility; has no effect.

          web_search_options: Web-search configuration. Accepted for OpenAI API compatibility; built-in web
              search is not supported. Only `null` (unset) is accepted.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        *,
        messages: Iterable[completion_create_params.Message],
        model: Union[
            str,
            Literal[
                "DeepSeek-V3.1",
                "DeepSeek-V3.2",
                "GLM-5.3",
                "Meta-Llama-3.3-70B-Instruct",
                "MiniMax-M3",
                "MiniMax-M3.1-Flash",
                "Nemotron-3-Ultra",
                "Qwen3-235B-A22B-Instruct-2507",
                "gemma-4-31B-it",
                "gpt-oss-120b",
            ],
        ],
        stream: bool,
        audio: Optional[object] | Omit = omit,
        chat_template_kwargs: Optional[completion_create_params.ChatTemplateKwargs] | Omit = omit,
        enable_queue_metrics: Optional[bool] | Omit = omit,
        frequency_penalty: Optional[Literal[0]] | Omit = omit,
        function_call: Optional[Literal["none", "auto"]] | Omit = omit,
        functions: Optional[Iterable[object]] | Omit = omit,
        ignore_eos: Optional[bool] | Omit = omit,
        logit_bias: Optional[object] | Omit = omit,
        logprobs: Optional[bool] | Omit = omit,
        max_completion_tokens: Optional[int] | Omit = omit,
        max_tokens: Optional[int] | Omit = omit,
        metadata: Optional[object] | Omit = omit,
        min_p: Optional[Literal[0]] | Omit = omit,
        min_tokens: Optional[Literal[0]] | Omit = omit,
        modalities: Optional[List[Literal["text"]]] | Omit = omit,
        moderation: Union[str, object, None] | Omit = omit,
        n: Optional[int] | Omit = omit,
        parallel_tool_calls: Optional[bool] | Omit = omit,
        prediction: Optional[object] | Omit = omit,
        presence_penalty: Optional[Literal[0]] | Omit = omit,
        prompt_cache_key: Optional[str] | Omit = omit,
        prompt_cache_options: Optional[object] | Omit = omit,
        prompt_cache_retention: Optional[str] | Omit = omit,
        reasoning_effort: Optional[Literal["minimal", "low", "medium", "high", "xhigh", "max"]] | Omit = omit,
        repetition_penalty: Optional[float] | Omit = omit,
        response_format: Optional[completion_create_params.ResponseFormat] | Omit = omit,
        safety_identifier: Optional[str] | Omit = omit,
        seed: Optional[int] | Omit = omit,
        service_tier: Optional[Literal["auto", "default"]] | Omit = omit,
        stop: Union[Optional[str], SequenceNotStr[str], None] | Omit = omit,
        stop_sequences: Union[str, SequenceNotStr[str], None] | Omit = omit,
        store: Optional[Literal[False]] | Omit = omit,
        stream_options: Optional[completion_create_params.StreamOptions] | Omit = omit,
        temperature: Optional[float] | Omit = omit,
        tool_choice: Optional[completion_create_params.ToolChoice] | Omit = omit,
        tools: Optional[Iterable[completion_create_params.Tool]] | Omit = omit,
        top_k: Optional[int] | Omit = omit,
        top_logprobs: Optional[int] | Omit = omit,
        top_p: Optional[float] | Omit = omit,
        user: Optional[str] | Omit = omit,
        verbosity: Optional[Literal["medium"]] | Omit = omit,
        web_search_options: Optional[object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CompletionCreateResponse | AsyncStream[ChatCompletionStreamResponse]:
        """
        Create chat-based completion

        Args:
          messages: A list of messages comprising the conversation so far.

          model: The model ID to use (e.g. gpt-oss-120b). See available
              [models](https://docs.sambanova.ai/docs/en/models/sambacloud-models)

          stream: If set, partial message deltas will be sent. Tokens will be sent as data-only
              [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#Event_stream_format)
              as they become available, with the stream terminated by a `data: [DONE]`
              message.

          audio: Audio-output parameters. Accepted for OpenAI API compatibility; audio output is
              not supported. Only `null` (unset) is accepted.

          chat_template_kwargs: A dictionary of additional keyword arguments to pass into the chat template. Use
              this to provide extra context or parameters that the model's chat template can
              process. Keys must be strings; values may be any valid JSON type.

          enable_queue_metrics: If true, the response includes a `queue_metrics` object with queueing metrics
              for the request.

          frequency_penalty: Penalizes new tokens based on their existing frequency in the text so far. Not
              currently implemented; only `0` (the default) is accepted.

          function_call: Deprecated OpenAI field, replaced by `tool_choice`. Only `none` and `auto` are
              accepted; forcing a specific function is not implemented.

          functions: Deprecated OpenAI field, replaced by `tools`. Only an empty list is accepted;
              the deprecated function-calling mechanism is not implemented.

          ignore_eos: Whether to ignore the EOS token and continue generating tokens after the EOS
              token is generated.

          logit_bias: Modify the likelihood of specified tokens appearing in the generation. Accepts a
              JSON object that maps tokens (specified by their token ID in the model
              tokenizer) to an associated bias value from -100 to 100. Mathematically, the
              bias is added to the logits generated by the model prior to sampling. Values
              between -1 and 1 should decrease or increase likelihood of selection; values
              like -100 or 100 should result in a ban or exclusive selection of the relevant
              token.

          logprobs: Whether to return log probabilities of the output tokens or not. If true,
              returns the log probabilities of each output token returned in the `content` of
              `message`.

          max_completion_tokens: The maximum number of tokens that can be generated in the chat completion. The
              total length of input tokens and generated tokens is limited by the model's
              context length.

          max_tokens: The maximum number of tokens that can be generated in the chat completion. The
              total length of input tokens and generated tokens is limited by the model's
              context length.

          metadata: Request metadata. Accepted for OpenAI API compatibility; has no effect.

          min_p: Minimum-probability sampling floor. Not implemented; only `0` (the default) is
              accepted.

          min_tokens: Minimum number of tokens to generate. Not implemented; only `0` (the default) is
              accepted.

          modalities: Output modalities. Accepted for OpenAI API compatibility; only text output is
              generated.

          moderation: Moderation configuration. Accepted for OpenAI API compatibility; moderation is
              not implemented. Only `null` (unset) is accepted.

          n: How many completions to generate for each prompt. **Note:** Because this
              parameter generates many completions, it can quickly consume your token quota.
              Use carefully and ensure that you have reasonable settings for `max_tokens`.

          parallel_tool_calls: Whether to enable parallel function calling during tool use.

          prediction: Predicted-output configuration. Accepted for OpenAI API compatibility; has no
              effect.

          presence_penalty: Penalizes new tokens based on whether they appear in the text so far. Not
              currently implemented; only `0` (the default) is accepted.

          prompt_cache_key: Prompt-cache key. Accepted for OpenAI API compatibility; has no effect.

          prompt_cache_options: Prompt-cache options. Accepted for OpenAI API compatibility; has no effect.

          prompt_cache_retention: Prompt-cache retention. Accepted for OpenAI API compatibility; has no effect.

          reasoning_effort: Value specifying the amount of reasoning the model is allowed to do, increasing
              it will increase the number of output reasoning tokens generated by the model,
              but will improve quality of the responses. allowed values are 'minimal', 'low',
              'medium', 'high', 'xhigh', 'max'

          repetition_penalty: Penalizes repeated tokens. A value of 1.0 applies no penalty; values above 1.0
              discourage repetition. Only supported for some models (currently MiniMax and
              gpt-oss models); silently ignored on models that do not support it.

          response_format: An object specifying the format that the model must output. Setting to
              `{ "type": "json_object"}` enables JSON mode, which will check the message the
              model generates is valid JSON. **Important:** when using JSON mode, you **must**
              also instruct the model to produce JSON yourself via a system or user message.
              Setting to `{ "type": "json_schema", "json_schema": {<your_schema>}"}` enables
              JSON schema mode, which will check the message the model generates is valid
              object of type <your_schema>. Setting to `{ "type": "text"}` is equivalent to
              the default plain text generation

          safety_identifier: End-user identifier for safety monitoring. Accepted for OpenAI API
              compatibility; has no effect.

          seed: If specified, our system will make a best effort to sample deterministically,
              such that repeated requests with the same `seed` and parameters should return
              the same result. Determinism is not guaranteed, and you should refer to the
              `system_fingerprint` response parameter to monitor changes in the backend.

          service_tier: Service tier. Accepted for OpenAI API compatibility; differentiated service
              tiers are not implemented, so every request uses the same tier.

          stop: Sequences where the API will stop generating tokens. The returned text will not
              contain the stop sequence.

          stop_sequences: Sequences where the model stops generating the response. Same as `stop`.

          store: Whether to store the request. Accepted for OpenAI API compatibility; requests
              are not stored.

          stream_options: Options for streaming response. Only set this when setting stream as true

          temperature: What sampling temperature to use, determines the degree of randomness in the
              response. between 0 and 2, Higher values like 0.8 will make the output more
              random, while lower values like 0.2 will make it more focused and deterministic.
              Is recommended altering this, top_p or top_k but not more than one of these.

          tool_choice: Controls which (if any) tool is called by the model. `none` means the model will
              not call any tool and instead generates a message. `auto` means the model can
              pick between generating a message or calling one or more tools. `required` means
              the model must call one or more tools. Specifying a particular tool via
              `{"type": "function", "function": {"name": "my_function"}}` forces the model to
              call that tool.

          tools: A list of tools the model may call. Use this to provide a list of functions the
              model may generate JSON inputs for.

          top_k: Amount limit of token choices. An alternative to sampling with temperature, the
              model considers the results of the first K tokens with higher probability. So 10
              means only the first 10 tokens with higher probability are considered. Is
              recommended altering this, top_p or temperature but not more than one of these.

          top_logprobs: An integer between 0 and 20 specifying the number of most likely tokens to
              return at each token position, each with an associated log probability.
              `logprobs` must be set to `true` if this parameter is used.

          top_p: Cumulative probability for token choices. An alternative to sampling with
              temperature, called nucleus sampling, where the model considers the results of
              the tokens with top_p probability mass. So 0.1 means only the tokens comprising
              the top 10% probability mass are considered. Is recommended altering this, top_k
              or temperature but not more than one of these.

          user: A unique identifier representing your end-user.

          verbosity: Response-verbosity hint. Accepted for OpenAI API compatibility; has no effect.

          web_search_options: Web-search configuration. Accepted for OpenAI API compatibility; built-in web
              search is not supported. Only `null` (unset) is accepted.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["messages", "model"], ["messages", "model", "stream"])
    async def create(
        self,
        *,
        messages: Iterable[completion_create_params.Message],
        model: Union[
            str,
            Literal[
                "DeepSeek-V3.1",
                "DeepSeek-V3.2",
                "GLM-5.3",
                "Meta-Llama-3.3-70B-Instruct",
                "MiniMax-M3",
                "MiniMax-M3.1-Flash",
                "Nemotron-3-Ultra",
                "Qwen3-235B-A22B-Instruct-2507",
                "gemma-4-31B-it",
                "gpt-oss-120b",
            ],
        ],
        audio: Optional[object] | Omit = omit,
        chat_template_kwargs: Optional[completion_create_params.ChatTemplateKwargs] | Omit = omit,
        enable_queue_metrics: Optional[bool] | Omit = omit,
        frequency_penalty: Optional[Literal[0]] | Omit = omit,
        function_call: Optional[Literal["none", "auto"]] | Omit = omit,
        functions: Optional[Iterable[object]] | Omit = omit,
        ignore_eos: Optional[bool] | Omit = omit,
        logit_bias: Optional[object] | Omit = omit,
        logprobs: Optional[bool] | Omit = omit,
        max_completion_tokens: Optional[int] | Omit = omit,
        max_tokens: Optional[int] | Omit = omit,
        metadata: Optional[object] | Omit = omit,
        min_p: Optional[Literal[0]] | Omit = omit,
        min_tokens: Optional[Literal[0]] | Omit = omit,
        modalities: Optional[List[Literal["text"]]] | Omit = omit,
        moderation: Union[str, object, None] | Omit = omit,
        n: Optional[int] | Omit = omit,
        parallel_tool_calls: Optional[bool] | Omit = omit,
        prediction: Optional[object] | Omit = omit,
        presence_penalty: Optional[Literal[0]] | Omit = omit,
        prompt_cache_key: Optional[str] | Omit = omit,
        prompt_cache_options: Optional[object] | Omit = omit,
        prompt_cache_retention: Optional[str] | Omit = omit,
        reasoning_effort: Optional[Literal["minimal", "low", "medium", "high", "xhigh", "max"]] | Omit = omit,
        repetition_penalty: Optional[float] | Omit = omit,
        response_format: Optional[completion_create_params.ResponseFormat] | Omit = omit,
        safety_identifier: Optional[str] | Omit = omit,
        seed: Optional[int] | Omit = omit,
        service_tier: Optional[Literal["auto", "default"]] | Omit = omit,
        stop: Union[Optional[str], SequenceNotStr[str], None] | Omit = omit,
        stop_sequences: Union[str, SequenceNotStr[str], None] | Omit = omit,
        store: Optional[Literal[False]] | Omit = omit,
        stream: Optional[Literal[False]] | Literal[True] | Omit = omit,
        stream_options: Optional[completion_create_params.StreamOptions] | Omit = omit,
        temperature: Optional[float] | Omit = omit,
        tool_choice: Optional[completion_create_params.ToolChoice] | Omit = omit,
        tools: Optional[Iterable[completion_create_params.Tool]] | Omit = omit,
        top_k: Optional[int] | Omit = omit,
        top_logprobs: Optional[int] | Omit = omit,
        top_p: Optional[float] | Omit = omit,
        user: Optional[str] | Omit = omit,
        verbosity: Optional[Literal["medium"]] | Omit = omit,
        web_search_options: Optional[object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CompletionCreateResponse | AsyncStream[ChatCompletionStreamResponse]:
        return await self._post(
            "/chat/completions",
            body=await async_maybe_transform(
                {
                    "messages": messages,
                    "model": model,
                    "audio": audio,
                    "chat_template_kwargs": chat_template_kwargs,
                    "enable_queue_metrics": enable_queue_metrics,
                    "frequency_penalty": frequency_penalty,
                    "function_call": function_call,
                    "functions": functions,
                    "ignore_eos": ignore_eos,
                    "logit_bias": logit_bias,
                    "logprobs": logprobs,
                    "max_completion_tokens": max_completion_tokens,
                    "max_tokens": max_tokens,
                    "metadata": metadata,
                    "min_p": min_p,
                    "min_tokens": min_tokens,
                    "modalities": modalities,
                    "moderation": moderation,
                    "n": n,
                    "parallel_tool_calls": parallel_tool_calls,
                    "prediction": prediction,
                    "presence_penalty": presence_penalty,
                    "prompt_cache_key": prompt_cache_key,
                    "prompt_cache_options": prompt_cache_options,
                    "prompt_cache_retention": prompt_cache_retention,
                    "reasoning_effort": reasoning_effort,
                    "repetition_penalty": repetition_penalty,
                    "response_format": response_format,
                    "safety_identifier": safety_identifier,
                    "seed": seed,
                    "service_tier": service_tier,
                    "stop": stop,
                    "stop_sequences": stop_sequences,
                    "store": store,
                    "stream": stream,
                    "stream_options": stream_options,
                    "temperature": temperature,
                    "tool_choice": tool_choice,
                    "tools": tools,
                    "top_k": top_k,
                    "top_logprobs": top_logprobs,
                    "top_p": top_p,
                    "user": user,
                    "verbosity": verbosity,
                    "web_search_options": web_search_options,
                },
                completion_create_params.CompletionCreateParamsStreaming
                if stream
                else completion_create_params.CompletionCreateParamsNonStreaming,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=cast(
                Any, CompletionCreateResponse
            ),  # Union types cannot be passed in as arguments in the type system
            stream=stream or False,
            stream_cls=AsyncStream[ChatCompletionStreamResponse],
        )


class CompletionsResourceWithRawResponse:
    def __init__(self, completions: CompletionsResource) -> None:
        self._completions = completions

        self.create = to_raw_response_wrapper(
            completions.create,
        )


class AsyncCompletionsResourceWithRawResponse:
    def __init__(self, completions: AsyncCompletionsResource) -> None:
        self._completions = completions

        self.create = async_to_raw_response_wrapper(
            completions.create,
        )


class CompletionsResourceWithStreamingResponse:
    def __init__(self, completions: CompletionsResource) -> None:
        self._completions = completions

        self.create = to_streamed_response_wrapper(
            completions.create,
        )


class AsyncCompletionsResourceWithStreamingResponse:
    def __init__(self, completions: AsyncCompletionsResource) -> None:
        self._completions = completions

        self.create = async_to_streamed_response_wrapper(
            completions.create,
        )
