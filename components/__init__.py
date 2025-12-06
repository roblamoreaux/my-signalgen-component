import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.const import CONF_ID

# Namespace for your external component
signalgen_ns = cg.esphome_ns.namespace("signalgen")

# Define C++ classes from your headers
AD9833Component = signalgen_ns.class_("AD9833Component", cg.Component)
MCP41010Component = signalgen_ns.class_("MCP41010Component", cg.Component)

# Configuration schema
CONFIG_SCHEMA = cv.Schema({
    cv.GenerateID(): cv.declare_id(AD9833Component),
    cv.GenerateID(): cv.declare_id(MCP41010Component),
})

async def to_code(config):
    # Instantiate AD9833
    ad = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(ad, config)

    # Instantiate MCP41010
    pot = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(pot, config)