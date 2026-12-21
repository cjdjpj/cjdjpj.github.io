import cloudinary

ids, cursor = [], None
while True:
    q = (cloudinary.Search()
         .expression('asset_folder="jiangcj.com"')
         .max_results(500))
    if cursor:
        q = q.next_cursor(cursor)
    res = q.execute()
    ids += [r["public_id"] for r in res["resources"]]
    cursor = res.get("next_cursor")
    if not cursor:
        break

print("\n".join(ids))
