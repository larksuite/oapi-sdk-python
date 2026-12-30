from .resource import *


class V1(object):
    def __init__(self, config: Config) -> None:
        self.agent_employee_session: AgentEmployeeSession = AgentEmployeeSession(config)
        self.session_message: SessionMessage = SessionMessage(config)
