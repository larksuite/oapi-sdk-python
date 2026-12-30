from .resource import *


class V1(object):
    def __init__(self, config: Config) -> None:
        self.mailgroup: Mailgroup = Mailgroup(config)
        self.mailgroup_alias: MailgroupAlias = MailgroupAlias(config)
        self.mailgroup_manager: MailgroupManager = MailgroupManager(config)
        self.mailgroup_member: MailgroupMember = MailgroupMember(config)
        self.mailgroup_permission_member: MailgroupPermissionMember = (
            MailgroupPermissionMember(config)
        )
        self.multi_entity: MultiEntity = MultiEntity(config)
        self.public_mailbox: PublicMailbox = PublicMailbox(config)
        self.public_mailbox_alias: PublicMailboxAlias = PublicMailboxAlias(config)
        self.public_mailbox_member: PublicMailboxMember = PublicMailboxMember(config)
        self.user: User = User(config)
        self.user_mailbox: UserMailbox = UserMailbox(config)
        self.user_mailbox_alias: UserMailboxAlias = UserMailboxAlias(config)
        self.user_mailbox_allow_sender: UserMailboxAllowSender = UserMailboxAllowSender(
            config
        )
        self.user_mailbox_blocked_sender: UserMailboxBlockedSender = (
            UserMailboxBlockedSender(config)
        )
        self.user_mailbox_draft: UserMailboxDraft = UserMailboxDraft(config)
        self.user_mailbox_event: UserMailboxEvent = UserMailboxEvent(config)
        self.user_mailbox_folder: UserMailboxFolder = UserMailboxFolder(config)
        self.user_mailbox_label: UserMailboxLabel = UserMailboxLabel(config)
        self.user_mailbox_mail_contact: UserMailboxMailContact = UserMailboxMailContact(
            config
        )
        self.user_mailbox_message: UserMailboxMessage = UserMailboxMessage(config)
        self.user_mailbox_message_attachment: UserMailboxMessageAttachment = (
            UserMailboxMessageAttachment(config)
        )
        self.user_mailbox_rule: UserMailboxRule = UserMailboxRule(config)
        self.user_mailbox_sent_message: UserMailboxSentMessage = UserMailboxSentMessage(
            config
        )
        self.user_mailbox_setting: UserMailboxSetting = UserMailboxSetting(config)
        self.user_mailbox_template: UserMailboxTemplate = UserMailboxTemplate(config)
        self.user_mailbox_template_attachment: UserMailboxTemplateAttachment = (
            UserMailboxTemplateAttachment(config)
        )
        self.user_mailbox_thread: UserMailboxThread = UserMailboxThread(config)
