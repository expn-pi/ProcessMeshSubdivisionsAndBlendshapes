class AuxMapLevels:

    @staticmethod
    def get_sorted_int_pair(vertex_0, vertex_1):

        is_0_smaller = vertex_0 < vertex_1

        if is_0_smaller:

            return [vertex_0, vertex_1]
        
        else:

            return [vertex_1, vertex_0]

    @staticmethod
    def debug_edge(edge_index, vertex_0, vertex_1):

        str_edge_index = str(edge_index)
        
        str_vertex_0 = str(vertex_0)
        str_vertex_1 = str(vertex_1)

        message =\
            "\t\tedge:\t" + str_edge_index + \
            "\t-\t(\t" + str_vertex_0 + \
            "\t,\t" + str_vertex_1 + "\t)"

        print(message)

    @staticmethod
    def debug_mid_point_data(
        vertex_0, vertex_1, mid_point
    ):
        str_vertex_0 = str(vertex_0)
        str_vertex_1 = str(vertex_1)
        str_mid_point = str(mid_point)

        message =\
            "\t\tnew edge child root\t" + str_vertex_0 + \
            "\t\tchild\t" + str_vertex_1 + \
            "\t\tmid point\t" + str_mid_point

        print(message)
        