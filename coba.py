from argparse import ArgumentParser

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul


def main():
    parser = ArgumentParser()
    parser.add_argument('--tanpa-commit', action='store_true')
    args = parser.parse_args()
    with Session(engine) as db:
        kode = 'IF25-21901'
        if db.scalar(select(Matkul).where(Matkul.kode == kode)) is None:
            db.add(Matkul(kode=kode, nama='Praktikum Basis Data', sks=3))
            if args.tanpa_commit:
                db.flush()
                print('INSERT dikirim, tetapi akan di-rollback saat sesi ditutup.')
            else:
                db.commit()
                print('Data disimpan permanen dengan commit.')
        else:
            print('Kode sudah ada; tidak ditambahkan lagi.')
        for matkul in db.scalars(select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)):
            print(f'{matkul.kode} | {matkul.nama} | {matkul.sks} SKS')


if __name__ == '__main__':
    main()
