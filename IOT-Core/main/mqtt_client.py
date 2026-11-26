from awscrt import io, mqtt, auth
from awsiot import mqtt_connection_builder

from . import config
from .message_handler import on_message


def create_connection():
    event_loop_group = io.EventLoopGroup(1)
    host_resolver = io.DefaultHostResolver(event_loop_group)
    client_bootstrap = io.ClientBootstrap(event_loop_group, host_resolver)

    credentials_provider = auth.AwsCredentialsProvider.new_static(
        config.ACCESS_KEY,
        config.SECRET_KEY,
        config.SESSION_TOKEN,
    )

    return mqtt_connection_builder.websockets_with_default_aws_signing(
        endpoint=config.ENDPOINT,
        client_bootstrap=client_bootstrap,
        region=config.REGION,
        credentials_provider=credentials_provider,
        client_id=config.CLIENT_ID,
        clean_session=False,
        keep_alive_secs=30,
    )


def connect(connection):
    print("Connecting to AWS IoT (WebSocket 443)...")
    connection.connect().result()
    print("Connected!")


def subscribe(connection):
    subscribe_future, packet_id = connection.subscribe(
        topic=config.TOPIC,
        qos=mqtt.QoS.AT_LEAST_ONCE,
        callback=on_message,
    )
    subscribe_future.result()
    print("Listening on:", config.TOPIC)
