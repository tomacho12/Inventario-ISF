'''Consumibles y elementos de proteccion (botas, cascos, guantes) contra la base real'''


def id_tipo(admin, nombre):
    tipos = admin.get("/tiposconsumibles/").get_json()
    return next(tipo["id"] for tipo in tipos if tipo["tipo"] == nombre)


def test_solo_los_tipos_epp_estan_marcados_como_proteccion(admin):
    tipos = admin.get("/tiposconsumibles/").get_json()
    epp = {tipo["tipo"] for tipo in tipos if tipo["es_proteccion"]}
    assert epp == {"Guantes", "Calzado de Seguridad", "Casco"}


def test_todo_consumible_epp_tiene_fila_en_elementos_proteccion(consultar):
    sin_fila = consultar("""
        SELECT c.id
        FROM consumibles c
        JOIN tipos_consumibles tc ON tc.id = c.tipos_consumibles_id
        LEFT JOIN elementos_proteccion ep ON ep.consumible_id = c.id
        WHERE tc.es_proteccion AND ep.consumible_id IS NULL
    """)
    assert sin_fila == []


def test_ningun_consumible_comun_tiene_fila_en_elementos_proteccion(consultar):
    de_mas = consultar("""
        SELECT c.id
        FROM consumibles c
        JOIN tipos_consumibles tc ON tc.id = c.tipos_consumibles_id
        JOIN elementos_proteccion ep ON ep.consumible_id = c.id
        WHERE NOT tc.es_proteccion
    """)
    assert de_mas == []


def test_botas_del_nodo_con_su_talle(admin, consultar):
    tipo_calzado = id_tipo(admin, "Calzado de Seguridad")
    esperadas = consultar(
        "SELECT COUNT(*) AS total FROM consumibles WHERE tipos_consumibles_id = %s AND nodo_id = 1",
        (tipo_calzado,)
    )[0]["total"]

    respuesta = admin.get(f"/consumibles/?tipo={tipo_calzado}").get_json()

    assert respuesta["total_registros"] == esperadas
    assert all(bota["talle"] for bota in respuesta["datos"])
    assert all(bota["tipo"] == "Calzado de Seguridad" for bota in respuesta["datos"])


def test_solo_muestra_consumibles_del_nodo_del_usuario(admin, consultar):
    del_nodo = consultar("SELECT COUNT(*) AS total FROM consumibles WHERE nodo_id = 1")[0]["total"]
    en_total = consultar("SELECT COUNT(*) AS total FROM consumibles")[0]["total"]

    respuesta = admin.get("/consumibles/").get_json()

    assert en_total > del_nodo
    assert respuesta["total_registros"] == del_nodo


def test_consumible_comun_y_casco_sin_talle(admin):
    datos = admin.get("/consumibles/?buscar=casco").get_json()["datos"]
    assert [c["talle"] for c in datos] == [None]

    datos = admin.get("/consumibles/?buscar=cable").get_json()["datos"]
    assert datos and all(c["talle"] is None for c in datos)


def test_filtro_por_talle(admin):
    tipo_calzado = id_tipo(admin, "Calzado de Seguridad")
    datos = admin.get(f"/consumibles/?tipo={tipo_calzado}&talle=41").get_json()["datos"]
    assert datos and all(bota["talle"] == "41" for bota in datos)


def test_buscar_no_distingue_acentos_ni_mayusculas(admin):
    con_acento = admin.get("/consumibles/?buscar=Ombú").get_json()
    sin_acento = admin.get("/consumibles/?buscar=OMBU").get_json()
    assert con_acento["total_registros"] == sin_acento["total_registros"] > 0


def test_con_stock_excluye_los_que_tienen_cantidad_cero(admin, consultar, base_limpia):
    consultar("UPDATE consumibles SET cantidad = 0 WHERE nombre = 'Martillo de mano'")

    sin_filtro = admin.get("/consumibles/?buscar=martillo").get_json()["datos"]
    con_stock = admin.get("/consumibles/?buscar=martillo&con_stock=true").get_json()["datos"]

    assert [c["cantidad"] for c in sin_filtro] == [0]
    assert con_stock == []


def test_borrar_un_consumible_borra_su_fila_de_proteccion(consultar, base_limpia):
    consultar("DELETE FROM movimientos_consumibles WHERE consumible_id = 23")
    consultar("DELETE FROM consumibles WHERE id = 23")
    assert consultar("SELECT * FROM elementos_proteccion WHERE consumible_id = 23") == []


# Alta de consumibles

def nueva_bota(admin, **cambios):
    return {
        "tipos_consumibles_id": id_tipo(admin, "Calzado de Seguridad"),
        "marca_id": 21,            # Ombú
        "nombre": "Bota de seguridad",
        "modelo": "Francés",
        "talle": "39",
        "cantidad": 4,
        "unidad_medida": "par",
        "obras_id": 1,
        **cambios,
    }


def test_crear_bota_guarda_el_talle_en_el_nodo_del_usuario(admin, consultar, base_limpia):
    respuesta = admin.post("/consumibles/", json=nueva_bota(admin))

    assert respuesta.status_code == 201, respuesta.get_json()
    creada = respuesta.get_json()
    assert (creada["talle"], creada["marca"], creada["obra"], creada["cantidad"]) == ("39", "Ombú", "Deposito Central", 4)
    assert consultar("SELECT nodo_id FROM consumibles WHERE id = %s", (creada["id"],))[0]["nodo_id"] == 1
    assert consultar("SELECT talle FROM elementos_proteccion WHERE consumible_id = %s", (creada["id"],)) == [{"talle": "39"}]


def test_la_bota_creada_aparece_en_el_listado_de_botas(admin, base_limpia):
    tipo_calzado = id_tipo(admin, "Calzado de Seguridad")
    antes = admin.get(f"/consumibles/?tipo={tipo_calzado}").get_json()["total_registros"]

    admin.post("/consumibles/", json=nueva_bota(admin))

    despues = admin.get(f"/consumibles/?tipo={tipo_calzado}&talle=39").get_json()
    assert despues["total_registros"] == 1
    assert admin.get(f"/consumibles/?tipo={tipo_calzado}").get_json()["total_registros"] == antes + 1


def test_crear_casco_sin_talle(admin, consultar, base_limpia):
    respuesta = admin.post("/consumibles/", json={
        "tipos_consumibles_id": id_tipo(admin, "Casco"), "nombre": "Casco blanco", "cantidad": 10,
    })

    assert respuesta.status_code == 201, respuesta.get_json()
    creado = respuesta.get_json()
    assert creado["talle"] is None
    assert consultar("SELECT talle FROM elementos_proteccion WHERE consumible_id = %s", (creado["id"],)) == [{"talle": None}]


def test_crear_consumible_comun_no_crea_fila_de_proteccion(admin, consultar, base_limpia):
    respuesta = admin.post("/consumibles/", json={
        "tipos_consumibles_id": id_tipo(admin, "Cable"), "nombre": "Cable 6mm", "cantidad": 100, "unidad_medida": "metros",
    })

    assert respuesta.status_code == 201, respuesta.get_json()
    assert consultar("SELECT * FROM elementos_proteccion WHERE consumible_id = %s", (respuesta.get_json()["id"],)) == []


def test_talle_en_consumible_comun_responde_400_y_no_guarda(admin, consultar):
    antes = consultar("SELECT COUNT(*) AS total FROM consumibles")[0]["total"]

    respuesta = admin.post("/consumibles/", json={
        "tipos_consumibles_id": id_tipo(admin, "Cable"), "nombre": "Cable", "cantidad": 1, "talle": "42",
    })

    assert respuesta.status_code == 400
    assert consultar("SELECT COUNT(*) AS total FROM consumibles")[0]["total"] == antes


def test_obra_de_otro_nodo_responde_400(admin, consultar):
    obra_otro_nodo = consultar("SELECT id FROM obras WHERE nodo_id <> 1 LIMIT 1")[0]["id"]
    respuesta = admin.post("/consumibles/", json=nueva_bota(admin, obras_id=obra_otro_nodo))
    assert respuesta.status_code == 400
    assert respuesta.get_json() == {"error": "La obra no existe en tu nodo."}


def test_marca_inexistente_responde_400(admin):
    respuesta = admin.post("/consumibles/", json=nueva_bota(admin, marca_id=9999))
    assert respuesta.status_code == 400
    assert "marca_id" in respuesta.get_json()["error"]


def test_el_alta_de_un_consumible_registra_su_ingreso(admin, consultar, base_limpia):
    creada = admin.post("/consumibles/", json=nueva_bota(admin)).get_json()

    ingreso = consultar("""
        SELECT m.motivo, m.ubicacion_origen, m.ubicacion_destino, mc.cantidad
        FROM movimientos_consumibles mc JOIN movimientos m ON m.id = mc.movimiento_id
        WHERE mc.consumible_id = %s
    """, (creada["id"],))
    assert ingreso == [{"motivo": "Ingreso", "ubicacion_origen": None, "ubicacion_destino": 1, "cantidad": 4}]


# Alta de un consumible que ya existe en la obra: se suma al mismo stock

DISCO = {"nombre": "Disco de corte 115mm", "marca_id": 1, "modelo": "Standard", "unidad_medida": "unidad", "obras_id": 1}


def test_alta_de_un_consumible_que_ya_existe_suma_al_stock(admin, consultar, base_limpia):
    # Seed: 80 discos de corte 115mm Bosch Standard en el Deposito Central (id 9)
    respuesta = admin.post("/consumibles/", json={**DISCO, "tipos_consumibles_id": id_tipo(admin, "Disco de Corte"), "cantidad": 100})

    assert respuesta.status_code == 201, respuesta.get_json()
    assert (respuesta.get_json()["id"], respuesta.get_json()["cantidad"], respuesta.get_json()["sumado"]) == (9, 180, True)
    assert consultar("SELECT COUNT(*) AS total FROM consumibles WHERE nombre = 'Disco de corte 115mm' AND obras_id = 1")[0]["total"] == 1
    ingresos = consultar("""
        SELECT mc.cantidad FROM movimientos_consumibles mc JOIN movimientos m ON m.id = mc.movimiento_id
        WHERE mc.consumible_id = 9 AND m.motivo = 'Ingreso' ORDER BY m.id
    """)
    assert [fila["cantidad"] for fila in ingresos] == [80, 100]


def test_alta_en_otra_obra_o_con_otro_talle_crea_otro_stock(admin, consultar, base_limpia):
    en_otra_obra = admin.post("/consumibles/", json={
        **DISCO, "tipos_consumibles_id": id_tipo(admin, "Disco de Corte"), "cantidad": 10, "obras_id": 2,
    }).get_json()
    otro_talle = admin.post("/consumibles/", json=nueva_bota(admin, talle="40", modelo="Francés", cantidad=1)).get_json()

    assert en_otra_obra["sumado"] is False and en_otra_obra["id"] != 9
    # Hay botas Ombu Frances talle 40 en el Deposito Central (id 23): esa se suma
    assert (otro_talle["sumado"], otro_talle["id"], otro_talle["cantidad"]) == (True, 23, 6)
    talle_39 = admin.post("/consumibles/", json=nueva_bota(admin, talle="39", cantidad=1)).get_json()
    assert talle_39["sumado"] is False
