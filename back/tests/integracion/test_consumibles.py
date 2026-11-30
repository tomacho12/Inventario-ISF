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
    consultar("DELETE FROM consumibles WHERE id = 23")
    assert consultar("SELECT * FROM elementos_proteccion WHERE consumible_id = 23") == []
