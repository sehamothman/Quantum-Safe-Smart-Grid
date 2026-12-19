
import pandapower as pp

# Create an empty electrical network
net = pp.create_empty_network()

# Create two buses
bus1 = pp.create_bus(net, vn_kv=20, name="Source")
bus2 = pp.create_bus(net, vn_kv=20, name="Substation 1")

# Connect the external power supply
pp.create_ext_grid(net, bus=bus1)

# Connect the buses
pp.create_line(
    net,
    from_bus=bus1,
    to_bus=bus2,
    length_km=2,
    std_type="NA2XS2Y 1x240 RM/25 12/20 kV"
)

# Add electricity consumption
pp.create_load(net, bus=bus2, p_mw=1.0, q_mvar=0.2)

# Run the power flow simulation
pp.runpp(net)

# Display results
print(net.res_bus)
