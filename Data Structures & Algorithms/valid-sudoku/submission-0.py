class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        boxes={}
        columns=[set() for _ in range(9)]
        for row_ind, row in enumerate(board):
            seen_in_row= set()
            for col_ind, num in enumerate(row):
                if num == ".":
                    continue
                box_keys=(row_ind//3,col_ind//3)
                if box_keys not in boxes:
                    boxes[box_keys]=set()
                seen_in_column=columns[col_ind]
                seen_in_boxes=boxes[box_keys]

                if (
                    num in seen_in_boxes
                    or num in seen_in_column
                    or num in seen_in_row
                ):
                    return False
                seen_in_row.add(num)
                seen_in_boxes.add(num)
                seen_in_column.add(num)
        return True
