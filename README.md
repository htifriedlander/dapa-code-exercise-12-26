# NYPL Python Code Exercise

Thanks for applying to NYPL! The following exercise is designed to gauge your familiarity with Python and backend development.
Please spend no more than 3 hours on this exercise. We're sure you have plenty of ideas and thoughts on how to make your code
absolutely perfect, but you will be given the opportunity to discuss that in the panel portion of the interview. For now, feel free to just think
about functionality.

While not disallowed, please be judicious with your use of AI, as you will be asked to explain your code choices during our discussion.

You may [fork](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/fork-a-repo) this project and send a link to your fork (if you have a Github account):

If you do not have a Github account (or wish to keep your account anonymous), feel free to clone the repo, do your work, and
then send a zip archive:
```
$ git clone git@github.com:NYPL/python-code-exercise.git
...
$ git archive --format=zip
```

## Background

This repository contains a simple Python FastAPI backend application.  Currently, the app contains a single endpoint:

```
GET /manifests/{uuid}
```

A `manifest` is a [IIIF](https://iiif.io/) Manifest, used to serve images and metadata on https://digitalcollections.nypl.org.

For instance: see [this item](https://digitalcollections.nypl.org/items/83051d90-c616-012f-15c7-58d385a7bc34)

![Example Item](assets/item.png)

The center panel panel contains a zoomable image and the right panel contains metadata about the image, both (more or less)
coming from the IIIF Manifest at https://api-collections.nypl.org/manifests/83051d90-c616-012f-15c7-58d385a7bc34

(You can get more examples by hitting the `Shuffle` button on the top right corner of [Digital
Collections](https://digitalcollections.nypl.org))

You can also note that the manifest itself contains a `metadata` key with the item's metadata in a specific format purpose built
for our image viewer:
```json
{
  "id": "https://api-collections.nypl.org/manifests/83051d90-c616-012f-15c7-58d385a7bc34",
  ...
  "metadata": [
    {
      "label": {
        "en": [
          "Collection"
        ]
      },
      "value": {
        "en": [
          "<span><a href='https://digitalcollections.nypl.org/collections/6681fc20-c52b-012f-4eb1-58d385a7bc34'>New York World's Fair 1939 and 1940 Incorporated records, [microform]</a></span>",
          "<span><a href='https://digitalcollections.nypl.org/collections/6681fc20-c52b-012f-4eb1-58d385a7bc34?filters=%5Bsubcollection%3Db2d3e990-040b-013d-dd85-0242ac110004%5D'>I. Central Files</a></span>",
          "<span><a href='https://digitalcollections.nypl.org/collections/6681fc20-c52b-012f-4eb1-58d385a7bc34?filters=%5Bsubcollection%3Df1f90040-040b-013d-fbf2-0242ac110003%5D'>Series 1.F. Card Index</a></span>",
          "<span><a href='https://digitalcollections.nypl.org/collections/6681fc20-c52b-012f-4eb1-58d385a7bc34?filters=%5Bsubcollection%3Dfe4142d0-040c-013d-ed25-0242ac110004%5D'>Stant-Stern</a></span>"
        ]
      }
    },
    {
      "label": {
        "en": [
          "Names"
        ]
      },
      "value": {
        "en": [
          "<span><a href='https://digitalcollections.nypl.org/search/index?filters=%5Bname%3DNew+York+World%27s+Fair+%281939-1940+%3A+New+York%2C+N.Y.%29%5D'>New York World's Fair (1939-1940 : New York, N.Y.)</a>  (Creator)</span>"
        ]
      }
    }
  ]
}
```

## The problem

Your task is to add a new API Endpoint:

```
GET /manifests/{uuid}/metadata-field/{field-name}
```

This endpoint should accept a `uuid` just like the existing endpoint, as well as a metadata field name, returning a list of the
values in the manifest's metadata object corresponding to that name.

Some light specs:

  1. You'll notice that all the metadata field names and values are organized within an object corresponding to a language code ("en": [....]). For the purposes of this exercise, you can assume everything is in English, and pull out the appropriate values from the `en` key in each object.

  2. Field names in the manifest can have spaces and other non-alphanumerics (for instance 'Dates / Origin'). You'll need to
  make sure your solution can work with a valid URL path and map to the representation in the manifest. The encoding is up to
  you, just be prepared to talk about it!

  3. Data should be returned as JSON

  4. Many of the fields contain HTML text as values. Feel free to just return the raw values, or decode the HTML into a data
  structure of your choice

To sum this up, requesting `GET /manifests/83051d90-c616-012f-15c7-58d385a7bc34/metadata-field/collection` should return
something like:
```
{
  "metadata-field": "collection",
  "metadata-value": [
    "<span><a href='https://digitalcollections.nypl.org/collections/6681fc20-c52b-012f-4eb1-58d385a7bc34'>New York World's Fair 1939 and 1940 Incorporated records, [microform]</a></span>",
    "<span><a href='https://digitalcollections.nypl.org/collections/6681fc20-c52b-012f-4eb1-58d385a7bc34?filters=%5Bsubcollection%3Db2d3e990-040b-013d-dd85-0242ac110004%5D'>I. Central Files</a></span>",
    "<span><a href='https://digitalcollections.nypl.org/collections/6681fc20-c52b-012f-4eb1-58d385a7bc34?filters=%5Bsubcollection%3Df1f90040-040b-013d-fbf2-0242ac110003%5D'>Series 1.F. Card Index</a></span>",
    "<span><a href='https://digitalcollections.nypl.org/collections/6681fc20-c52b-012f-4eb1-58d385a7bc34?filters=%5Bsubcollection%3Dfe4142d0-040c-013d-ed25-0242ac110004%5D'>Stant-Stern</a></span>"
  ]
}
```

## Running the project

To run this project, you should just need `Docker`:

```
$ docker compose up --build --watch
```

Your app should be available at `http://localhost:8000`
