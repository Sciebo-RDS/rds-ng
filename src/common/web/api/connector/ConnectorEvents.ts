import { Type } from "class-transformer";

import { EventComposer } from "../../core/messaging/composers/EventComposer";
import { MessageBuilder } from "../../core/messaging/composers/MessageBuilder";
import { Event } from "../../core/messaging/Event";
import { Message } from "../../core/messaging/Message";
import { type AuthorizationSettings } from "../../data/entities/authorization/AuthorizationSettings";
import { type ConnectorCategoryID, type ConnectorID, ConnectorLogos, ConnectorOptions } from "../../data/entities/connector/Connector";
import { MetadataProfileContainer, type MetadataProfileContainerList } from "../../data/entities/metadata/MetadataProfileContainer";

/**
 * Emitted by a connector to let the server know about its existence.
 */
@Message.define("event/connector/announce")
export class ConnectorAnnounceEvent extends Event {
    public readonly connector_id: ConnectorID = "";

    public readonly display_name: string = "";
    public readonly description: string = "";
    public readonly category: ConnectorCategoryID = "";

    public readonly authorization_public: AuthorizationSettings = { strategy: "", config: {} };
    public readonly authorization_private: AuthorizationSettings = { strategy: "", config: {} };
    public readonly options: ConnectorOptions = ConnectorOptions.Default;

    // @ts-ignore
    @Type(() => ConnectorLogos)
    public readonly logos: ConnectorLogos = new ConnectorLogos();

    // @ts-ignore
    @Type(() => MetadataProfileContainer)
    public readonly metadata_profiles: MetadataProfileContainerList = [];

    /**
     * Helper function to easily build this message.
     */
    public static build(
        messageBuilder: MessageBuilder,
        connectorID: ConnectorID,
        name: string,
        description: string,
        category: ConnectorCategoryID,
        authorizationPublic: AuthorizationSettings,
        authorizationPrivate: AuthorizationSettings,
        options: ConnectorOptions,
        logos: ConnectorLogos,
        metadataProfiles: MetadataProfileContainerList,
        chain: Message | null = null
    ): EventComposer<ConnectorAnnounceEvent> {
        return messageBuilder.buildEvent(
            ConnectorAnnounceEvent,
            {
                connector_id: connectorID,
                display_name: name,
                description: description,
                category: category,
                authorization_public: authorizationPublic,
                authorization_private: authorizationPrivate,
                options: options,
                logos: logos,
                metadata_profiles: metadataProfiles
            },
            chain
        );
    }
}
