"""
Задание 4.
Написать функцию для перевода графа из одного представления в другое.

Аргументы функции:
1. graph — граф;
2. from_representation — название начального представления графа;
3. to_representation — название требуемого представления графа.

Функция возвращает граф в требуемом представлении.

Поддерживаемые представления:
- adjacency_matrix
- incidence_matrix
- adjacency_list
- edge_list

Упорядоченный список дуг можно использовать как входное представление,
но переводить граф в него по условию задания не требуется.
"""

from task2 import (
    ADJACENCY_MATRIX,
    INCIDENCE_MATRIX,
    ADJACENCY_LIST,
    EDGE_LIST,
    ORDERED_EDGE_LIST,
)


def adjacency_matrix_to_edges(matrix):
    """
    Переводит матрицу смежности в список дуг.
    """
    edges = []

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] != 0:
                edges.append((i, j))

    return edges


def incidence_matrix_to_edges(matrix):
    """
    Переводит матрицу инцидентности в список дуг.

    Используем правило:
    1  — дуга выходит из вершины;
    -1 — дуга входит в вершину.
    """
    edges = []

    if not matrix:
        return edges

    vertex_count = len(matrix)
    edge_count = len(matrix[0])

    for edge_index in range(edge_count):
        start_vertex = None
        end_vertex = None

        for vertex in range(vertex_count):
            value = matrix[vertex][edge_index]

            if value == 1:
                start_vertex = vertex
            elif value == -1:
                end_vertex = vertex

        if start_vertex is not None and end_vertex is not None:
            edges.append((start_vertex, end_vertex))

    return edges


def adjacency_list_to_edges(adjacency_list):
    """
    Переводит список смежности в список дуг.
    """
    edges = []

    for start_vertex, neighbours in adjacency_list.items():
        for end_vertex in neighbours:
            edges.append((start_vertex, end_vertex))

    return edges


def graph_to_edges(graph, representation):
    """
    Приводит граф из любого представления к списку дуг.
    """
    if representation == "adjacency_matrix":
        return adjacency_matrix_to_edges(graph)

    if representation == "incidence_matrix":
        return incidence_matrix_to_edges(graph)

    if representation == "adjacency_list":
        return adjacency_list_to_edges(graph)

    if representation == "edge_list":
        return list(graph)

    if representation == "ordered_edge_list":
        return sorted(list(graph))

    raise ValueError(f"Неизвестное начальное представление графа: {representation}")


def get_vertices_from_edges(edges):
    """
    Получает отсортированный список вершин из списка дуг.
    """
    vertices = set()

    for start, end in edges:
        vertices.add(start)
        vertices.add(end)

    return sorted(vertices)


def edges_to_adjacency_matrix(edges):
    """
    Переводит список дуг в матрицу смежности.
    """
    vertices = get_vertices_from_edges(edges)

    if not vertices:
        return []

    size = max(vertices) + 1
    matrix = [[0 for _ in range(size)] for _ in range(size)]

    for start, end in edges:
        matrix[start][end] = 1

    return matrix


def edges_to_incidence_matrix(edges):
    """
    Переводит список дуг в матрицу инцидентности.

    Используем правило:
    1  — дуга выходит из вершины;
    -1 — дуга входит в вершину.
    """
    vertices = get_vertices_from_edges(edges)

    if not vertices:
        return []

    vertex_count = max(vertices) + 1
    edge_count = len(edges)

    matrix = [[0 for _ in range(edge_count)] for _ in range(vertex_count)]

    for edge_index, (start, end) in enumerate(edges):
        matrix[start][edge_index] = 1
        matrix[end][edge_index] = -1

    return matrix


def edges_to_adjacency_list(edges):
    """
    Переводит список дуг в список смежности.
    """
    vertices = get_vertices_from_edges(edges)
    adjacency_list = {vertex: [] for vertex in vertices}

    for start, end in edges:
        adjacency_list[start].append(end)

    return adjacency_list


def convert_graph(graph, from_representation, to_representation):
    """
    Переводит граф из одного представления в другое.

    Возможные значения from_representation:
    - adjacency_matrix
    - incidence_matrix
    - adjacency_list
    - edge_list
    - ordered_edge_list

    Возможные значения to_representation:
    - adjacency_matrix
    - incidence_matrix
    - adjacency_list
    - edge_list
    """
    edges = graph_to_edges(graph, from_representation)

    if to_representation == "adjacency_matrix":
        return edges_to_adjacency_matrix(edges)

    if to_representation == "incidence_matrix":
        return edges_to_incidence_matrix(edges)

    if to_representation == "adjacency_list":
        return edges_to_adjacency_list(edges)

    if to_representation == "edge_list":
        return edges

    raise ValueError(f"Неизвестное требуемое представление графа: {to_representation}")


if __name__ == "__main__":
    print("Задание 4. Перевод графа из одного представления в другое")
    print()

    print("Из списка смежности в матрицу смежности:")
    print(convert_graph(ADJACENCY_LIST, "adjacency_list", "adjacency_matrix"))
    print()

    print("Из матрицы смежности в список дуг:")
    print(convert_graph(ADJACENCY_MATRIX, "adjacency_matrix", "edge_list"))
    print()

    print("Из списка дуг в матрицу инцидентности:")
    print(convert_graph(EDGE_LIST, "edge_list", "incidence_matrix"))
    print()

    print("Из матрицы инцидентности в список смежности:")
    print(convert_graph(INCIDENCE_MATRIX, "incidence_matrix", "adjacency_list"))
    print()

    print("Из упорядоченного списка дуг в матрицу смежности:")
    print(convert_graph(ORDERED_EDGE_LIST, "ordered_edge_list", "adjacency_matrix"))
    print()