import os

import lark_oapi as lark


class EnvTenantAccessTokenProvider:
    def retrieve_token(self) -> str:
        return os.environ["LARK_TENANT_ACCESS_TOKEN"]


def on_message(data: lark.im.v1.P2ImMessageReceiveV1) -> None:
    print("Received im.message.receive_v1")


if __name__ == "__main__":
    handler = lark.EventDispatcherHandler.builder("", "").register_p2_im_message_receive_v1(on_message).build()
    client = lark.ws.Client(
        os.environ["LARK_APP_ID"], "",
        tenant_access_token_provider=EnvTenantAccessTokenProvider(),
        event_handler=handler,
    )
    client.start()
