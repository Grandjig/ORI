CREATE CONSTRAINT episodic_uuid IF NOT EXISTS
FOR (e:Episodic) REQUIRE e.uuid IS UNIQUE;

CREATE CONSTRAINT entity_uuid IF NOT EXISTS
FOR (e:Entity) REQUIRE e.uuid IS UNIQUE;

CREATE INDEX episodic_name IF NOT EXISTS
FOR (e:Episodic) ON (e.name);

CREATE INDEX entity_name IF NOT EXISTS
FOR (e:Entity) ON (e.name);
